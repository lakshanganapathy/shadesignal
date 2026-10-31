"""Validate ShadeSignal priority-scoring output."""

from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = (
    BASE_DIR
    / "processed"
    / "arizona_shadesignal_priority.csv"
)


print("Loading priority dataset...")

df = pd.read_csv(
    INPUT_FILE,
    dtype={"GEOID": str},
)

print(f"Total tracts: {len(df)}")


# ---------------------------------------------------------
# Separate scored and unscored tracts
# ---------------------------------------------------------

scored = df.dropna(
    subset=[
        "priority_score",
        "priority_rank",
    ]
).copy()

unscored = df[
    df["priority_score"].isna()
].copy()

print(f"Scored tracts: {len(scored)}")
print(f"Unscored tracts: {len(unscored)}")


# ---------------------------------------------------------
# 1. Priority score range
# ---------------------------------------------------------

score_min = scored["priority_score"].min()
score_max = scored["priority_score"].max()

assert score_min >= 0.0
assert score_max <= 1.0

print()
print("PASS: priority scores are between 0 and 1.")
print(
    f"Score range: "
    f"{score_min:.4f} to {score_max:.4f}"
)


# ---------------------------------------------------------
# 2. Rank completeness
# ---------------------------------------------------------

expected_ranks = set(
    range(1, len(scored) + 1)
)

actual_ranks = set(
    scored["priority_rank"].astype(int)
)

assert actual_ranks == expected_ranks

print(
    "PASS: ranks are complete and unique "
    f"from 1 to {len(scored)}."
)


# ---------------------------------------------------------
# 3. Highest score must have rank 1
# ---------------------------------------------------------

highest = scored.loc[
    scored["priority_score"].idxmax()
]

assert int(highest["priority_rank"]) == 1

print(
    "PASS: highest priority score has rank 1."
)


# ---------------------------------------------------------
# 4. Lowest score must have final rank
# ---------------------------------------------------------

lowest = scored.loc[
    scored["priority_score"].idxmin()
]

assert int(lowest["priority_rank"]) == len(scored)

print(
    "PASS: lowest priority score has final rank."
)


# ---------------------------------------------------------
# 5. Complete records must have no missing score values
# ---------------------------------------------------------

scoring_columns = [
    "heat_priority",
    "canopy_deficit",
    "vulnerability_priority",
    "priority_score",
    "priority_rank",
    "heat_contribution",
    "canopy_contribution",
    "vulnerability_contribution",
]

assert not scored[
    scoring_columns
].isna().any().any()

print(
    "PASS: scored tracts contain all scoring outputs."
)


# ---------------------------------------------------------
# 6. Contributions must sum to priority score
# ---------------------------------------------------------

contribution_total = (
    scored["heat_contribution"]
    + scored["canopy_contribution"]
    + scored["vulnerability_contribution"]
)

difference = (
    contribution_total
    - scored["priority_score"]
).abs()

max_difference = difference.max()

assert max_difference < 1e-9

print(
    "PASS: criterion contributions sum to "
    "priority score."
)

print(
    f"Maximum numerical difference: "
    f"{max_difference:.12f}"
)


# ---------------------------------------------------------
# 7. Unscored records should have incomplete source data
# ---------------------------------------------------------

if len(unscored) > 0:

    incomplete_source = unscored[
        [
            "summer_lst_c",
            "canopy_pct",
            "svi",
        ]
    ].isna().any(axis=1)

    assert incomplete_source.all()

print(
    "PASS: unscored tracts have incomplete "
    "source data."
)


# ---------------------------------------------------------
# 8. Normalized criteria should remain between 0 and 1
# ---------------------------------------------------------

normalized_columns = [
    "heat_priority",
    "canopy_deficit",
    "vulnerability_priority",
]

for column in normalized_columns:

    assert scored[column].between(
        0.0,
        1.0,
        inclusive="both",
    ).all()

print(
    "PASS: normalized criteria are between 0 and 1."
)


# ---------------------------------------------------------
# Show highest and lowest priority locations
# ---------------------------------------------------------

display_columns = [
    "priority_rank",
    "GEOID",
]

if "COUNTY" in df.columns:
    display_columns.append("COUNTY")

display_columns.extend(
    [
        "summer_lst_c",
        "canopy_pct",
        "svi",
        "priority_score",
    ]
)


print()
print("TOP 10 PRIORITY TRACTS")
print("----------------------")

print(
    scored.sort_values(
        "priority_rank"
    )[display_columns]
    .head(10)
    .to_string(index=False)
)


print()
print("BOTTOM 10 PRIORITY TRACTS")
print("-------------------------")

print(
    scored.sort_values(
        "priority_rank"
    )[display_columns]
    .tail(10)
    .to_string(index=False)
)


print()
print("PRIORITY VALIDATION COMPLETE")
print("----------------------------")

print(
    f"{len(scored)} tracts successfully scored."
)

print(
    f"{len(unscored)} tracts retained without "
    "scores because required source data "
    "were incomplete."
)

print(
    "\nPriority values are screening indicators, "
    "not planting recommendations."
)
"""Calculate transparent ShadeSignal screening priorities.

Uses real Arizona tract-level ShadeSignal data and climate-priority-kit
to calculate normalized criteria, priority scores, ranks, and score
contributions.

The resulting scores are screening indicators, not planting
recommendations.
"""

from pathlib import Path

import pandas as pd

from climate_priority_kit import (
    normalize_criterion,
    rank_scores,
    score_breakdown,
    score_options,
)


# ---------------------------------------------------------
# Paths
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
PROCESSED_DIR = BASE_DIR / "processed"

INPUT_FILE = PROCESSED_DIR / "arizona_shadesignal_master.csv"
OUTPUT_FILE = PROCESSED_DIR / "arizona_shadesignal_priority.csv"


# ---------------------------------------------------------
# Baseline decision weights
# ---------------------------------------------------------

WEIGHTS = {
    "heat": 0.40,
    "canopy_deficit": 0.30,
    "vulnerability": 0.30,
}


# ---------------------------------------------------------
# Load data
# ---------------------------------------------------------

print("Loading ShadeSignal master dataset...")

df = pd.read_csv(
    INPUT_FILE,
    dtype={"GEOID": str},
)

required_columns = {
    "GEOID",
    "canopy_pct",
    "summer_lst_c",
    "svi",
}

missing_columns = required_columns - set(df.columns)

if missing_columns:
    raise ValueError(
        "Missing required columns: "
        + ", ".join(sorted(missing_columns))
    )

print(f"Total Arizona tracts: {len(df)}")


# ---------------------------------------------------------
# Identify complete records
# ---------------------------------------------------------

complete_mask = df[
    [
        "canopy_pct",
        "summer_lst_c",
        "svi",
    ]
].notna().all(axis=1)

complete = df.loc[complete_mask].copy()

print(f"Tracts with complete scoring data: {len(complete)}")
print(f"Tracts excluded from scoring: {len(df) - len(complete)}")


# ---------------------------------------------------------
# Normalize criteria
#
# Heat:
# Higher surface temperature = higher screening priority.
#
# Canopy:
# Lower existing canopy = higher screening priority.
#
# Vulnerability:
# Higher SVI = higher screening priority.
# ---------------------------------------------------------

complete["heat_priority"] = normalize_criterion(
    complete["summer_lst_c"].tolist(),
    direction="higher",
)

complete["canopy_deficit"] = normalize_criterion(
    complete["canopy_pct"].tolist(),
    direction="lower",
)

complete["vulnerability_priority"] = normalize_criterion(
    complete["svi"].tolist(),
    direction="higher",
)


# ---------------------------------------------------------
# Build options for climate-priority-kit
# ---------------------------------------------------------

options = {}

for row in complete.itertuples():
    options[row.GEOID] = {
        "heat": row.heat_priority,
        "canopy_deficit": row.canopy_deficit,
        "vulnerability": row.vulnerability_priority,
    }


# ---------------------------------------------------------
# Calculate priority scores
# ---------------------------------------------------------

scores = score_options(
    options,
    WEIGHTS,
)

complete["priority_score"] = complete["GEOID"].map(scores)


# ---------------------------------------------------------
# Rank tracts
# ---------------------------------------------------------

ranking = rank_scores(scores)

rank_lookup = {
    geoid: rank
    for rank, (geoid, _score) in enumerate(
        ranking,
        start=1,
    )
}

complete["priority_rank"] = complete["GEOID"].map(rank_lookup)


# ---------------------------------------------------------
# Calculate explainable score contributions
# ---------------------------------------------------------

heat_contributions = {}
canopy_contributions = {}
vulnerability_contributions = {}

for geoid, criteria in options.items():

    breakdown = score_breakdown(
        criteria,
        WEIGHTS,
    )

    contributions = breakdown["contributions"]

    heat_contributions[geoid] = contributions["heat"]
    canopy_contributions[geoid] = contributions["canopy_deficit"]
    vulnerability_contributions[geoid] = contributions[
        "vulnerability"
    ]


complete["heat_contribution"] = complete["GEOID"].map(
    heat_contributions
)

complete["canopy_contribution"] = complete["GEOID"].map(
    canopy_contributions
)

complete["vulnerability_contribution"] = complete["GEOID"].map(
    vulnerability_contributions
)


# ---------------------------------------------------------
# Merge scoring results back into complete Arizona dataset
#
# Tracts with incomplete source data remain in the output
# but keep missing priority values.
# ---------------------------------------------------------

score_columns = [
    "GEOID",
    "heat_priority",
    "canopy_deficit",
    "vulnerability_priority",
    "priority_score",
    "priority_rank",
    "heat_contribution",
    "canopy_contribution",
    "vulnerability_contribution",
]

result = df.merge(
    complete[score_columns],
    on="GEOID",
    how="left",
)


# ---------------------------------------------------------
# Save
# ---------------------------------------------------------

result.to_csv(
    OUTPUT_FILE,
    index=False,
)

print()
print("Priority calculation complete.")
print(f"Output: {OUTPUT_FILE}")

print()
print("Baseline weights:")
print("  Heat              : 40%")
print("  Canopy deficit    : 30%")
print("  Vulnerability     : 30%")

print()
print("Top 10 screening priorities:")

display_columns = [
    "priority_rank",
    "GEOID",
]

if "COUNTY" in result.columns:
    display_columns.append("COUNTY")

display_columns.extend(
    [
        "summer_lst_c",
        "canopy_pct",
        "svi",
        "priority_score",
    ]
)

top_10 = (
    result.dropna(subset=["priority_rank"])
    .sort_values("priority_rank")
    .head(10)
)

print(
    top_10[display_columns].to_string(
        index=False
    )
)

print()
print(
    "NOTE: Priority scores identify locations for further "
    "screening and investigation. They are not planting "
    "recommendations."
)
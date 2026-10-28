from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# --------------------------------------------------
# PAGE SETUP
# --------------------------------------------------

st.set_page_config(
    page_title="ShadeSignal",
    page_icon="🌳",
    layout="wide",
)


# --------------------------------------------------
# LOAD DEMONSTRATION DATA
# --------------------------------------------------

DATA_PATH = Path(__file__).parent / "data" / "demo_cells.csv"
df = pd.read_csv(DATA_PATH)


# --------------------------------------------------
# SIMPLE STYLING
# --------------------------------------------------

st.markdown(
    """
    <style>
        .block-container {
            max-width: 1250px;
            padding-top: 1.5rem;
            padding-bottom: 4rem;
        }

        .hero {
            padding: 4.5rem 0 3.5rem 0;
            max-width: 1000px;
        }

        .eyebrow {
            font-size: 0.85rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            margin-bottom: 1.2rem;
        }

        .hero-title {
            font-size: 5rem;
            font-weight: 750;
            line-height: 0.98;
            letter-spacing: -0.04em;
            margin-bottom: 1.5rem;
        }

        .hero-subtitle {
            font-size: 1.45rem;
            line-height: 1.6;
            max-width: 760px;
            margin-bottom: 1.5rem;
        }

        .hero-note {
            font-size: 0.95rem;
            line-height: 1.6;
            max-width: 820px;
            padding-left: 1rem;
            border-left: 3px solid;
            margin-top: 2rem;
        }

        .section-label {
            font-size: 0.8rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            margin-top: 4rem;
            margin-bottom: 0.5rem;
        }

        .section-title {
            font-size: 2.6rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            margin-bottom: 1rem;
        }

        .section-space {
            margin-top: 3.5rem;
        }

        div[data-testid="stMetric"] {
            padding: 1.1rem 0;
        }

        div[data-testid="stMetricValue"] {
            font-size: 2.4rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# HERO / HOME
# --------------------------------------------------
 

st.markdown(
    """
<div class="hero">
<div class="eyebrow">URBAN HEAT · TREE CANOPY · DECISION SUPPORT</div>
<div class="hero-title">Where should<br>shade matter most?</div>
<div class="hero-subtitle">
ShadeSignal explores how urban form, vegetation, and vulnerability
can inform transparent tree-canopy prioritization.
</div>
<div class="hero-note">
<strong>Research communication prototype.</strong>
The public explorer uses illustrative demonstration data,
not measured neighborhood observations or official planting recommendations.
</div>
</div>
""",
    unsafe_allow_html=True,
)
 
 
# --------------------------------------------------
# RESEARCH OVERVIEW
# --------------------------------------------------

st.markdown(
    '<div class="section-label">THE RESEARCH</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-title">From urban form to planting priority</div>',
    unsafe_allow_html=True,
)

st.write(
    """
    The motivating West Chandler research divides the study area into
    a fine spatial grid, models land-surface temperature, explores
    increased-canopy scenarios, and prioritizes feasible locations
    using cooling potential, vulnerability, and canopy deficit.
    """
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Research grid",
        "10,000 cells",
    )
    st.caption("100 × 100 spatial analysis grid")

with col2:
    st.metric(
        "Canopy scenarios",
        "3",
    )
    st.caption("+10%, +20%, and +30% canopy")

with col3:
    st.metric(
        "Approx. grid scale",
        "26 m",
    )
    st.caption("Approximate cell width")

# --------------------------------------------------
# EXPLORE
# --------------------------------------------------

st.markdown('<div class="section-space"></div>', unsafe_allow_html=True)
#----------newly added------------------

# --------------------------------------------------
# EXPLORE INTRODUCTION
# --------------------------------------------------

st.markdown(
    '<div class="section-label">EXPLORE</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-title">See the urban heat pattern</div>',
    unsafe_allow_html=True,
)

st.write(
    """
    This simplified 4 × 5 demonstration grid shows how modeled
    land-surface temperature can vary across urban cells. Hover over
    the grid to inspect individual locations.
    """
)
# --------------------------------------------------
# VISUAL HEAT GRID
# --------------------------------------------------

heat_grid = (
    df.pivot(
        index="row",
        columns="col",
        values="modeled_lst",
    )
    .sort_index(ascending=False)
)

heatmap = go.Figure(
    data=go.Heatmap(
        z=heat_grid.values,
        x=[str(col) for col in heat_grid.columns],
        y=heat_grid.index,
        text=[
            [f"{row}{col}" for col in heat_grid.columns]
            for row in heat_grid.index
        ],
        texttemplate="%{text}<br>%{z:.1f} °C",
        hovertemplate=(
            "Cell %{text}<br>"
            "Modeled LST: %{z:.1f} °C"
            "<extra></extra>"
        ),
        colorscale="RdYlGn_r",
        colorbar=dict(
            title="Modeled<br>LST °C",
        ),
    )
)

heatmap.update_layout(
    title="Illustrative modeled urban-heat grid",
    xaxis_title="Grid column",
    yaxis_title="Grid row",
    height=450,
)

st.plotly_chart(
    heatmap,
    use_container_width=True,
)

st.caption(
    "Illustrative demonstration grid — not measured neighborhood temperatures."
)

#---------------newly added---------------

st.markdown("## Explore the demonstration grid")

st.write(
    """
    Select a demonstration cell to explore its urban characteristics
    and modeled canopy-cooling scenarios.
    """
)

# --------------------------------------------------
# CELL EXPLORER
# --------------------------------------------------

st.markdown(
    '<div class="section-label">CELL PROFILE</div>',
    unsafe_allow_html=True,
)

selected_cell = st.selectbox(
    "Choose a demonstration grid cell",
    df["cell_id"].tolist(),
)

cell = df.loc[df["cell_id"] == selected_cell].iloc[0]

green_percent = cell["green_fraction"] * 100
vulnerability_percent = cell["social_vulnerability"] * 100
canopy_deficit = (1 - cell["green_fraction"]) * 100


# --------------------------------------------------
# CELL PROFILE METRICS
# --------------------------------------------------

st.markdown(
    f'<div class="section-title">Cell {selected_cell}</div>',
    unsafe_allow_html=True,
)

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric(
        "Modeled LST",
        f"{cell['modeled_lst']:.1f} °C",
    )

with m2:
    st.metric(
        "Green fraction",
        f"{green_percent:.0f}%",
    )

with m3:
    st.metric(
        "Social vulnerability",
        f"{vulnerability_percent:.0f}%",
    )

with m4:
    st.metric(
        "Illustrative priority",
        cell["priority"],
    )

st.caption(
    f"Built fraction: {cell['built_fraction']:.2f}  •  "
    f"Canopy deficit: {canopy_deficit:.0f}%"
)


# --------------------------------------------------
# WHY THIS CELL?
# --------------------------------------------------

st.markdown("### Why might this cell receive attention?")

if cell["priority"] == "High":
    explanation = (
        "This demonstration cell combines relatively limited vegetation, "
        "higher vulnerability, and stronger modeled cooling potential. "
        "Together, those factors produce a higher illustrative priority."
    )

elif cell["priority"] == "Medium":
    explanation = (
        "This demonstration cell shows a moderate combination of vegetation, "
        "vulnerability, and modeled cooling potential, resulting in a "
        "medium illustrative priority."
    )

else:
    explanation = (
        "This demonstration cell has comparatively more vegetation and/or "
        "lower vulnerability and modeled cooling potential, resulting in a "
        "lower illustrative priority."
    )

st.write(explanation)

st.caption(
    "Priority labels are illustrative demonstration categories, "
    "not official planning classifications."
)


# --------------------------------------------------
# CANOPY SCENARIO ANALYSIS
# --------------------------------------------------

st.markdown("### What if canopy increased?")

scenario_labels = [
    "Current",
    "+10% canopy",
    "+20% canopy",
    "+30% canopy",
]

temperatures = [
    cell["modeled_lst"],
    cell["modeled_lst"] - cell["cooling_10"],
    cell["modeled_lst"] - cell["cooling_20"],
    cell["modeled_lst"] - cell["cooling_30"],
]

scenario_fig = go.Figure()

scenario_fig.add_trace(
    go.Scatter(
        x=scenario_labels,
        y=temperatures,
        mode="lines+markers+text",
        text=[f"{value:.1f} °C" for value in temperatures],
        textposition="top center",
        line=dict(width=3),
        marker=dict(size=11),
    )
)

scenario_fig.update_layout(
    title=f"Illustrative canopy scenarios — Cell {selected_cell}",
    xaxis_title="Canopy scenario",
    yaxis_title="Modeled land-surface temperature (°C)",
    height=430,
    showlegend=False,
    margin=dict(t=70, b=50),
)

st.plotly_chart(
    scenario_fig,
    use_container_width=True,
)

s1, s2, s3 = st.columns(3)

with s1:
    st.metric(
        "+10% canopy",
        f"-{cell['cooling_10']:.1f} °C",
    )

with s2:
    st.metric(
        "+20% canopy",
        f"-{cell['cooling_20']:.1f} °C",
    )

with s3:
    st.metric(
        "+30% canopy",
        f"-{cell['cooling_30']:.1f} °C",
    )

st.info(
    "These are illustrative modeled scenario differences. "
    "They are not measured or guaranteed real-world temperature reductions."
)

# --------------------------------------------------
# HOW IT WORKS
# --------------------------------------------------
 
st.markdown(
    '<div class="section-label">HOW IT WORKS</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-title">From city data to planting priority</div>',
    unsafe_allow_html=True,
)

st.write(
    """
    ShadeSignal simplifies the research workflow into five stages.
    The original study combines urban spatial information, a
    physics-informed neural network, canopy scenarios, and transparent
    prioritization.
    """
)

p1, p2, p3, p4, p5 = st.columns(5)

with p1:
    st.markdown("### 01")
    st.markdown("**Urban form**")
    st.caption(
        "Built fraction, green fraction, and vulnerability describe each grid cell."
    )

with p2:
    st.markdown("### →")
    st.markdown("**PINN**")
    st.caption(
        "A physics-informed neural network models land-surface temperature."
    )

with p3:
    st.markdown("### →")
    st.markdown("**Temperature**")
    st.caption(
        "The model produces a land-surface-temperature estimate for each cell."
    )

with p4:
    st.markdown("### →")
    st.markdown("**Canopy scenarios**")
    st.caption(
        "+10%, +20%, and +30% vegetation scenarios estimate modeled cooling."
    )

with p5:
    st.markdown("### →")
    st.markdown("**Priority**")
    st.caption(
        "Cooling potential, vulnerability, and canopy deficit support ranking."
    )


st.markdown("### What is a PINN?")

st.write(
    """
    A **Physics-Informed Neural Network (PINN)** is a neural network
    trained not only to fit data, but also to respect selected physical
    expectations.

    In the motivating research, the model uses **built fraction,
    green fraction, and social vulnerability** as inputs and produces
    a modeled land-surface-temperature value. The training objective
    also discourages relationships that conflict with the study's
    urban-heat assumptions.
    """
)

st.info(
    "ShadeSignal does not retrain the PINN. It communicates the existing "
    "research workflow through an interactive demonstration."
)

# --------------------------------------------------
# INTERVENTIONS
# --------------------------------------------------

st.markdown(
    '<div class="section-label">CANOPY SCENARIOS</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-title">What if the city added more shade?</div>',
    unsafe_allow_html=True,
)

st.write(
    """
    The motivating research explores three hypothetical increases in
    vegetation. These scenarios help compare how modeled land-surface
    temperature responds as canopy assumptions change.
    """
)

i1, i2, i3 = st.columns(3)

with i1:
    st.markdown("### +10%")
    st.markdown("**Incremental canopy**")
    st.caption(
        "A modest increase used to examine an initial modeled cooling response."
    )

with i2:
    st.markdown("### +20%")
    st.markdown("**Moderate canopy**")
    st.caption(
        "A larger vegetation scenario used to compare additional modeled cooling."
    )

with i3:
    st.markdown("### +30%")
    st.markdown("**Expanded canopy**")
    st.caption(
        "The largest research scenario used to explore stronger modeled cooling potential."
    )

st.caption(
    "These are modeled scenario comparisons—not guaranteed real-world "
    "temperature reductions."
)


# --------------------------------------------------
# LIMITATIONS
# --------------------------------------------------

st.markdown('<div class="section-space"></div>', unsafe_allow_html=True)
st.markdown("## Limitations")

st.warning(
    """
    This explorer is a research communication prototype.

    - The public demonstration grid uses illustrative data.
    - The motivating research used a physics-based synthetic LST reference.
    - Social vulnerability in the research was simulated rather than actual
      neighborhood demographic data.
    - The research model was not validated against measured local
      temperature observations.
    - ShadeSignal is not an official municipal planning or tree-placement tool.
    """
)


# --------------------------------------------------
# SOURCES
# --------------------------------------------------

# --------------------------------------------------
# SOURCES
# --------------------------------------------------

st.markdown(
    '<div class="section-label">SOURCES</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-title">Research & references</div>',
    unsafe_allow_html=True,
)

st.write(
    """
    ShadeSignal is primarily based on the accompanying urban-heat,
    tree-canopy, and physics-informed neural-network research project.

    **Project research**

    - Hyperlocal urban-heat and tree-canopy prioritization study
    - Physics-informed neural-network methodology for modeled
      land-surface temperature

    **Background & inspiration**

    - MIT Climate Project — AI-powered digital twins for urban-tree monitoring
    - Trees as Infrastructure — urban-tree planning and infrastructure
    - Planetizen — AI, urban forestry, and climate resilience
    - OpenStreetMap — geospatial context used in the motivating research

    The public ShadeSignal demonstration uses illustrative data rather
    than publishing the original research dataset.
    """
)


# --------------------------------------------------
# FEEDBACK
# --------------------------------------------------

st.markdown('<div class="section-space"></div>', unsafe_allow_html=True)
st.markdown("## Feedback")

feedback = st.radio(
    "Was this explorer easy to understand?",
    ["Yes", "Somewhat", "No"],
    horizontal=True,
)

if st.button("Submit feedback"):
    st.success("Thank you for the feedback.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "ShadeSignal • Research communication prototype • "
    "Illustrative demonstration data"
)
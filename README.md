# ShadeSignal

**Interactive urban-heat and tree-canopy research explorer.**

ShadeSignal translates an urban-heat and tree-placement research workflow into an interactive public-facing demonstration. It explores how urban form, vegetation, social vulnerability, modeled land-surface temperature, and canopy scenarios can support transparent tree-canopy prioritization.

## Features

- Interactive modeled urban-heat grid
- Grid-cell profiles
- Built and green fraction exploration
- Social-vulnerability context
- +10%, +20%, and +30% canopy scenarios
- Modeled cooling comparisons
- Tree-canopy priority exploration
- Plain-language explanation of the Physics-Informed Neural Network (PINN) workflow
- Research limitations and provenance

## Run Locally

Clone the repository and install the required packages:

```bash
pip install -r requirements.txt
```

Start ShadeSignal:

```bash
streamlit run app.py
```

Then open the local Streamlit URL in your browser.

## Research Workflow

ShadeSignal communicates the following research workflow:

```text
Urban spatial information
        ↓
Built fraction + green fraction + social vulnerability
        ↓
Physics-Informed Neural Network (PINN)
        ↓
Modeled land-surface temperature
        ↓
+10% / +20% / +30% canopy scenarios
        ↓
Modeled cooling potential
        ↓
Planting priority
```

## Demonstration Data

The public explorer uses a small illustrative grid designed to demonstrate the research concepts and interaction.

The demonstration values are **not measured neighborhood observations** and should not be interpreted as official planting recommendations.

## Limitations

ShadeSignal is a research communication prototype, not a municipal planning system.

The motivating research used a physics-based synthetic land-surface-temperature reference and simulated social-vulnerability values. The research model was not validated against measured local temperature observations.

## Technology

- Python
- Streamlit
- Pandas
- Plotly

## License

MIT License


ShadeSignal
│
├── Real public data
│   ├── NASA MODIS LST — heat
│   ├── USDA Tree Canopy — canopy
│   └── CDC/ATSDR SVI — vulnerability
│
├── Python processing
│   └── 1,765 Arizona census tracts
│
├── Next.js + MapLibre
│   └── statewide interactive explorer
│
└── Decision support
    ├── switch indicators
    ├── inspect census tracts
    └── compare up to 3 candidates

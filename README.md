# ShadeSignal

**Arizona decision-support explorer for urban heat, tree canopy, and social vulnerability using real public data.**

ShadeSignal is an interactive geospatial screening tool designed to help explore where shade-related interventions may merit further investigation across Arizona.

The application combines publicly available environmental and social datasets at the census-tract level and presents them through an interactive statewide map. Users can explore heat, tree canopy, and social vulnerability independently, inspect individual census tracts, and compare candidate locations side by side.

> **ShadeSignal is a screening and discussion tool, not a tree-planting prescription.**

## Live Demo

**ShadeSignal:**  
https://shadesignal-seven.vercel.app

## What ShadeSignal Does

ShadeSignal brings together three complementary indicators:

- **Summer surface heat**
- **Tree canopy**
- **Social vulnerability**

The application allows users to:

- Explore census tracts across Arizona
- Switch between Heat, Canopy, and Vulnerability map layers
- Select individual census tracts
- Inspect the underlying indicator values
- View the source and year associated with each indicator
- Identify reasons a location may merit further investigation
- Compare up to three candidate census tracts side by side
- Review data coverage before interpreting a location
- Explore an optional, transparent screening score with visible criteria weights
- Consider additional field-verification requirements before action

## Public Data Sources

ShadeSignal currently uses three real public datasets.

### Tree Canopy

**Source:** USDA Forest Service  
**Year:** 2022  
**Indicator:** Tree-canopy percentage

Public tree-canopy raster data are spatially aggregated to Arizona census tracts.

### Summer Surface Heat

**Source:** NASA MODIS  
**Product:** MOD11A2.061  
**Period:** May–September 2023  
**Indicator:** Daytime land-surface temperature

Quality-control information supplied with the MODIS product is used during processing before summer observations are summarized by census tract.

**Important:** MODIS land-surface temperature represents the temperature of the Earth's surface observed by satellite. It is not the same as ambient air temperature.

### Social Vulnerability

**Source:** CDC/ATSDR Social Vulnerability Index  
**Year:** 2022  
**Field:** `RPL_THEMES`

The overall SVI percentile ranking provides relative social-vulnerability context for each census tract.

## Geographic Unit

ShadeSignal currently operates at the **2022 Arizona census-tract level**.

The processing pipeline contains approximately **1,765 Arizona census tracts**. Some indicators may be unavailable for individual tracts because of source-data coverage or quality filtering.

Missing values are preserved as missing rather than replaced with invented values.

## Data Pipeline

The current ShadeSignal workflow is:

```text
2022 Arizona Census Tracts
          │
          ├──────── USDA Tree Canopy
          │               │
          │        Canopy aggregation
          │               │
          ├──────── NASA MODIS LST
          │               │
          │        Quality filtering
          │        Summer aggregation
          │               │
          └──────── CDC/ATSDR SVI
                          │
                          ▼
               Join by Census GEOID
                          │
                          ▼
              Arizona Master Dataset
                          │
                  CSV + GeoJSON
                          │
                          ▼
                ShadeSignal Web App
```

The resulting master dataset contains fields including:

```text
GEOID
COUNTY
LOCATION
canopy_pct
summer_lst_c
svi
```

## Interactive Explorer

The web application provides three map views.

### Heat

Displays spatial variation in summer daytime MODIS land-surface temperature.

### Canopy

Displays estimated tree-canopy percentage by census tract.

### Vulnerability

Displays CDC/ATSDR overall Social Vulnerability Index values.

Selecting a census tract opens a candidate-location panel containing the available indicators and their provenance.

## Candidate Comparison

Users can add up to **three census tracts** to the comparison panel.

For each selected location, ShadeSignal displays:

```text
County
Census tract GEOID
Summer surface heat
Tree canopy
Social vulnerability
```

The comparison exposes the individual indicators alongside an optional screening score. The score is calculated from normalized heat (higher values increase the score), canopy deficit (lower canopy increases the score), and social vulnerability (higher values increase the score), weighted 40%, 30%, and 30% respectively. Min-max normalization is performed across Arizona tracts with complete values for all three indicators. Tracts missing any input are not scored. Scores and ranks can change when the statewide dataset changes; they are not validated measures of need or planting recommendations.

For example, two locations can have similar surface temperatures while having substantially different canopy coverage or social vulnerability.

## Why Investigate?

ShadeSignal provides simple screening observations based on available indicators, such as:

- Elevated summer surface heat
- Higher summer surface heat
- Low tree canopy
- Very low tree canopy
- Moderate relative social vulnerability
- Higher relative social vulnerability

These observations are intended to help identify locations for additional investigation.

They are **not automatic planting recommendations**.

## Field Verification

A census tract identified through ShadeSignal still requires local investigation.

Factors not currently represented by the statewide screening data include:

- Land ownership
- Irrigation and water availability
- Underground and overhead utilities
- Existing infrastructure
- Tree-species suitability
- Right-of-way constraints
- Site-specific planting feasibility
- Community priorities
- Local planning requirements

Therefore, ShadeSignal should be used as an initial screening layer rather than a final decision system.

## Project Structure

```text
shadesignal/
│
├── data-processing/
│   ├── build_master_dataset.py
│   ├── calculate_canopy_by_tract.py
│   ├── calculate_heat_by_tract.py
│   ├── create_arizona_boundary.py
│   ├── download_canopy.py
│   ├── join_svi.py
│   ├── validate_canopy.py
│   ├── validate_heat_locations.py
│   │
│   ├── raw/
│   │   └── source datasets
│   │
│   └── processed/
│       ├── arizona_shadesignal_master.csv
│       ├── arizona_shadesignal_master.geojson
│       ├── canopy_by_tract.csv
│       ├── canopy_svi_by_tract.csv
│       └── heat_by_tract.csv
│
├── streamlit-v1/
│   └── original ShadeSignal research prototype
│
├── web/
│   ├── public/
│   │   └── data/
│   │       ├── arizona_shadesignal.csv
│   │       └── arizona_shadesignal.geojson
│   │
│   └── src/
│       ├── app/
│       └── components/
│           └── ArizonaMap.tsx
│
├── LICENSE
└── README.md
```

## Technology

### Data Processing

- Python
- pandas
- GeoPandas
- Rasterio
- Rasterstats

### Web Application

- Next.js
- React
- TypeScript
- MapLibre GL JS
- Motion
- OpenStreetMap basemap

### Deployment

- GitHub — source control and project history
- Vercel — production deployment

## Run the Web Application Locally

Clone the repository:

```bash
git clone https://github.com/lakshanganapathy/shadesignal.git
cd shadesignal/web
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev -- --webpack
```

Then open:

```text
http://localhost:3000
```

## Reproducibility

The repository includes the Python scripts used to process and combine the public datasets.

Large downloaded raster files are excluded from Git because of their size. Processed CSV and GeoJSON outputs required by the web application are retained in the repository.

This separation keeps the repository manageable while preserving the processing methodology and application-ready results.

## Current MVP Status

Implemented:

- [x] Arizona statewide census-tract explorer
- [x] Real USDA tree-canopy data
- [x] Real NASA MODIS land-surface-temperature data
- [x] Real CDC/ATSDR social-vulnerability data
- [x] Heat map layer
- [x] Canopy map layer
- [x] Vulnerability map layer
- [x] Census-tract detail panel
- [x] Data provenance
- [x] Data-coverage reporting
- [x] Candidate comparison for up to three tracts
- [x] GitHub repository
- [x] Production deployment on Vercel

Planned:

- [x] Transparent multi-indicator screening methodology and visible score contributions
- [ ] Candidate shortlist export
- [ ] Downloadable comparison results
- [ ] Improved map legends and responsive behavior
- [ ] Integration with the project's reusable Python analysis package
- [ ] Additional validation and documentation

## Relationship to the Python Package

A separate reusable Python analysis package has been developed as part of the broader project work.

**The current deployed ShadeSignal application does not yet use that package directly.**

The planned integration is:

```text
Public datasets
      ↓
Reusable Python analysis package
      ↓
Transparent screening calculations
      ↓
ShadeSignal processed dataset
      ↓
Interactive web application
```

Once that integration is implemented and validated, the repository will document the exact package version, API calls, calculations, and resulting outputs.

This distinction is intentional so that the project does not claim an integration that has not yet been implemented.

## Limitations

ShadeSignal currently has several important limitations:

1. Satellite land-surface temperature is not equivalent to air temperature.
2. Census tracts are relatively large geographic units and may hide substantial within-tract variation.
3. Tree-canopy estimates depend on the resolution and methodology of the source dataset.
4. SVI represents relative social vulnerability and should not be interpreted as a direct measure of heat exposure.
5. The three indicators currently represent different source years.
6. Missing source observations may result in incomplete indicator coverage for some tracts.
7. ShadeSignal does not currently evaluate parcel ownership, water availability, utilities, planting feasibility, or species selection.
8. The screening score is a relative comparison of the included Arizona tracts, not an official planting-priority recommendation.

## Purpose

ShadeSignal demonstrates how environmental data engineering, geospatial analysis, and web development can be combined to turn multiple public datasets into an accessible decision-support interface.

The goal is not to replace local planning expertise. It is to make the underlying evidence easier to explore, compare, and discuss.

## License

MIT License

# ShadeSignal — Data & Method Sources

This document records the public datasets and methodological references used
to build the ShadeSignal demonstration.

ShadeSignal is an exploratory climate-data project. It is not an official
municipal heat-risk assessment or tree-planting plan.

## 1. USDA Forest Service — NLCD Tree Canopy Cover

**Provider:** USDA Forest Service

**Dataset / service:** NLCD Tree Canopy Cover (TCC), CONUS ImageServer

**Year requested:** 2022

**Official service endpoint:**

https://imagery.geoplatform.gov/iipp/rest/services/Vegetation/USFS_EDW_NLCD_TCC_CONUS/ImageServer

**Accessed:** November 2026

### Use in ShadeSignal

ShadeSignal requests the 2022 tree-canopy raster for the Arizona geographic
extent from the USDA Forest Service ImageServer.

The Arizona extent is derived from Census tract boundaries and the canopy
raster is saved locally as:

`arizona_tree_canopy_2022.tif`

The raster is subsequently processed and aggregated to census tracts for use
in the ShadeSignal demonstration.

### Important limitation

Tree-canopy cover is one environmental indicator. It does not by itself
measure heat exposure, cooling benefit, tree health, planting feasibility,
or whether a particular location is suitable for additional trees.

## 2. CDC/ATSDR — Social Vulnerability Index

**Provider:** Centers for Disease Control and Prevention / Agency for Toxic
Substances and Disease Registry (CDC/ATSDR)

**Dataset:** Social Vulnerability Index (SVI)

**Local source file:** `ARIZONA.csv`

**Official source:**

https://www.atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html

**Accessed:** November 2026

### Use in ShadeSignal

ShadeSignal uses census-tract Social Vulnerability Index information to add
community-level context to the tree-canopy analysis.

The processing pipeline retains:

- `FIPS` — census tract identifier;
- `COUNTY`;
- `LOCATION`; and
- `RPL_THEMES` — overall SVI percentile ranking.

The SVI data is joined to the canopy dataset using the 11-digit census tract
identifier.

The resulting derived dataset is saved as:

`canopy_svi_by_tract.csv`

### Missing and invalid values

The processing pipeline treats `RPL_THEMES` values outside the valid 0–1
range as unavailable data.

Negative CDC values such as `-999` are therefore converted to missing values
rather than being interpreted as vulnerability scores.

### Important limitation

SVI is a population-level screening measure.

ShadeSignal does not use SVI to characterize individual people or households,
and a higher SVI value should not by itself be interpreted as an instruction
to perform a particular intervention.

## 3. U.S. Census Bureau — TIGER/Line Census Tracts

**Provider:** U.S. Census Bureau

**Dataset:** TIGER/Line Census Tract boundaries

**Year:** 2022

**Geography:** Arizona census tracts

**Local source file:** `tl_2022_04_tract.shp`

**Official source:**

https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.2022.html

**Accessed:** November 2026

### Use in ShadeSignal

ShadeSignal uses the 2022 Arizona census-tract boundaries as the common
geographic framework for the analysis.

The tract boundaries are used by multiple processing steps, including:

- defining the Arizona analysis extent;
- aggregating tree-canopy information by tract;
- aggregating heat-related information by tract;
- joining tract-level datasets; and
- creating geographic outputs for visualization.

The tract identifier provides the geographic key used to connect environmental
and community-context information.

### Important limitation

TIGER/Line files provide geographic boundaries and identifiers. They do not
themselves contain environmental measurements or social-vulnerability scores.

Census tracts are also larger geographic units, so tract-level results should
not be interpreted as exact street-level conditions.

## 4. Combined Demonstration Dataset

During development, public data sources were combined into a tract-level
dataset used by the ShadeSignal demonstration.

Example derived file:

`canopy_svi_by_tract.csv`

The combined dataset links geographic areas with selected canopy and social
vulnerability attributes for exploratory visualization.

Derived values should not be interpreted as an official city prioritization
dataset.

## 5. ShadeSignal Method

ShadeSignal presents environmental and community-context information together
to help users explore questions related to urban heat, shade, vegetation, and
potential interventions.

The project is designed around transparent exploration rather than a black-box
recommendation system.

Displayed priority or intervention information should be interpreted as
exploratory/model-based information, not as an authorized planting decision.

## 6. Data Interpretation

ShadeSignal distinguishes between source data, derived values, and modeled or
illustrative outputs where applicable.

The application does not claim that:

- a displayed location requires a tree;
- planting a tree will produce a guaranteed temperature reduction;
- displayed values represent exact street-level heat exposure;
- a priority value is an official municipal ranking; or
- the application replaces field assessment or professional planning.

## 7. Additional Factors Not Fully Modeled

Real-world shade and tree-placement decisions may also depend on:

- utilities and underground infrastructure;
- right-of-way restrictions;
- land ownership;
- irrigation availability;
- soil conditions;
- tree species;
- mature canopy dimensions;
- maintenance requirements;
- pedestrian activity;
- existing built shade;
- local planning requirements; and
- community priorities.

## 8. Data Access and Attribution

The datasets used by ShadeSignal originate from public government sources.

Before using ShadeSignal outputs for research, planning, or another
application, users should consult the original source documentation for the
appropriate dataset version, methodology, licensing/use conditions, and
updates.

Data-source access dates and exact source URLs should be recorded when the
datasets are refreshed.
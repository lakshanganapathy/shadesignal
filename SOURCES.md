# ShadeSignal — Data & Method Sources

This document records the public datasets and methodological references used
to build the ShadeSignal demonstration.

ShadeSignal is an exploratory climate-data project. It is not an official
municipal heat-risk assessment or tree-planting plan.

## 1. U.S. Forest Service — Tree Canopy Cover

**Provider:** U.S. Forest Service (USFS)

**Use in ShadeSignal:**  
Tree-canopy information is used to represent vegetation/tree-cover conditions
within the demonstration area.

ShadeSignal uses canopy information as one input for exploring locations where
additional shade or tree-related interventions may be worth investigating.

**Data type:** Public geospatial/raster data.

**Important limitation:**  
Canopy coverage does not by itself measure heat exposure, cooling benefit,
tree health, planting feasibility, or the suitability of a location for a new
tree.

## 2. CDC/ATSDR Social Vulnerability Index

**Provider:** Centers for Disease Control and Prevention / Agency for Toxic
Substances and Disease Registry (CDC/ATSDR)

**Dataset:** Social Vulnerability Index (SVI)

**Version used:** 2020

**Use in ShadeSignal:**  
SVI information is used to provide community-level social-vulnerability
context alongside environmental information.

**Important limitation:**  
SVI is a population-level screening dataset. ShadeSignal does not use it to
make claims about individual residents or households.

## 3. U.S. Census Bureau — TIGER/Line

**Provider:** U.S. Census Bureau

**Dataset:** TIGER/Line geographic boundaries

**Use in ShadeSignal:**  
Census geographic boundaries are used to associate and visualize information
at geographic areas such as census tracts.

**Important limitation:**  
Geographic boundaries provide spatial organization and do not themselves
represent environmental conditions or community need.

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
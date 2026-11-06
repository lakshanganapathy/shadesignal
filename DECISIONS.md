# ShadeSignal — Design Decisions

This document records the major design choices, assumptions, scope boundaries,
and limitations of ShadeSignal.

## 1. Project Purpose

ShadeSignal is a public-facing climate-data exploration project focused on
urban heat, tree canopy, social vulnerability, and potential shade-related
interventions.

Its purpose is to make environmental and community-context data easier to
explore and understand.

ShadeSignal is not an official municipal planning or tree-placement system.

## 2. Why Urban Heat and Shade

Extreme heat is influenced by the built environment, vegetation, shade,
surface characteristics, and other local conditions.

ShadeSignal focuses on tree canopy and related contextual information because
these factors can help users explore questions about where additional shade
or vegetation may deserve investigation.

The application does not assume that every low-canopy location should receive
a tree.

## 3. Public Data First

ShadeSignal was designed to use publishable public datasets rather than
private or unpublished research data.

The demonstration combines environmental and community-context information
from sources such as:

- U.S. Forest Service tree-canopy data;
- CDC/ATSDR Social Vulnerability Index; and
- U.S. Census Bureau geographic data.

Detailed provenance is recorded in `SOURCES.md`.

## 4. Geographic Resolution

Census tracts and other available geographic units are used for exploratory
visualization.

These geographic summaries should not be interpreted as exact street-level
conditions.

Conditions may vary substantially within a tract.

## 5. Social Vulnerability

Social Vulnerability Index information is included to provide community-level
context.

ShadeSignal does not use SVI to characterize individual residents or
households.

Environmental information and social-vulnerability information are displayed
together for exploration rather than to make deterministic claims about
community need.

## 6. Intervention Interpretation

Any intervention or priority information shown by ShadeSignal is exploratory.

A higher displayed priority does not mean that a location has been approved
for tree planting or that planting is feasible.

Real-world decisions require additional information such as land ownership,
utilities, irrigation, soil, species suitability, maintenance, right-of-way
requirements, field inspection, and community input.

## 7. No Guaranteed Cooling Claims

ShadeSignal does not claim that an intervention will produce a guaranteed
temperature reduction.

Urban heat outcomes depend on many interacting factors, including weather,
surface materials, building geometry, vegetation, shade, evapotranspiration,
and local microclimate.

## 8. Technology Choices

A web-based interface was selected so the project could be explored without
requiring users to install analysis software.

The interface emphasizes:

- interactive exploration;
- clear explanations;
- visible source attribution;
- responsive presentation; and
- explicit limitations.

The implementation favors a focused public demonstration over a complex
production backend.

## 9. Scope Decisions

The portfolio release intentionally does not attempt to provide:

- official city planting recommendations;
- exact street-level temperature forecasts;
- real-time heat monitoring;
- automated planting-site approval;
- infrastructure or utility clearance;
- tree-species selection;
- guaranteed cooling estimates;
- citywide operational deployment; or
- a replacement for professional urban-forestry planning.

These features were excluded to keep the project understandable, inspectable,
and appropriately scoped.

## 10. Relationship to Research

ShadeSignal is intended to communicate and explore ideas related to urban
heat and tree/shade prioritization.

It should not be interpreted as a new peer-reviewed research result or as
evidence that the demonstration has been operationally validated by a city or
nonprofit organization.

## 11. Transparency

The project is designed to distinguish source data, derived data, modeled
information, and illustrative examples where applicable.

Important assumptions and limitations should remain visible to users rather
than being hidden behind the visualization.

## 12. Current Status

ShadeSignal is a deployed portfolio demonstration.

Its current purpose is to demonstrate climate-data communication,
interactive exploration, transparent methodology, and responsible
presentation of environmental decision-support concepts.
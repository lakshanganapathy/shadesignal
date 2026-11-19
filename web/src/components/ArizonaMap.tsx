"use client";

import { useEffect, useRef, useState } from "react";
import { motion, AnimatePresence } from "motion/react";

import {
  Map,
  NavigationControl,
  LngLatBounds,
  setWorkerUrl,
  type Map as MapLibreMap,
} from "maplibre-gl";

import "maplibre-gl/dist/maplibre-gl.css";

setWorkerUrl("/maplibre-gl-worker.mjs");

type ViewMode =
  | "heat"
  | "canopy"
  | "vulnerability"
  | "priority";

  type SelectedArea = {
  geoid: string;
  county: string;
  location: string;

  canopy: number | null;
  heat: number | null;
  svi: number | null;

  priorityScore: number | null;
  priorityRank: number | null;

  heatContribution: number | null;
  canopyContribution: number | null;
  vulnerabilityContribution: number | null;
};
type PriorityArea = {
  geoid: string;
  county: string;
  score: number;
  rank: number;
};

function numberOrNull(value: unknown): number | null {
  if (value === null || value === undefined || value === "") {
    return null;
  }

  const parsed = Number(value);
  return Number.isFinite(parsed) ? parsed : null;
}

function getCoverage(area: SelectedArea) {
  return [area.canopy, area.heat, area.svi].filter(
    (value) => value !== null
  ).length;
}

function getInterpretation(area: SelectedArea) {
  const observations: string[] = [];

  if (area.heat !== null) {
    if (area.heat >= 48) {
      observations.push("Higher summer surface heat");
    } else if (area.heat >= 44) {
      observations.push("Elevated summer surface heat");
    }
  }

  if (area.canopy !== null) {
    if (area.canopy < 5) {
      observations.push("Very low tree canopy");
    } else if (area.canopy < 10) {
      observations.push("Low tree canopy");
    }
  }

  if (area.svi !== null) {
    if (area.svi >= 0.75) {
      observations.push(
        "Higher relative social vulnerability"
      );
    } else if (area.svi >= 0.5) {
      observations.push(
        "Moderate relative social vulnerability"
      );
    }
  }

  if (observations.length === 0) {
    return [
      "Available indicators do not trigger the current screening thresholds.",
    ];
  }

  return observations;
}

export default function ArizonaMap() {
  const mapContainer =
    useRef<HTMLDivElement | null>(null);

  const mapRef =
    useRef<MapLibreMap | null>(null);

  const [selectedArea, setSelectedArea] =
    useState<SelectedArea | null>(null);

  const [viewMode, setViewMode] =
    useState<ViewMode>("heat");

  const [mapStatus, setMapStatus] =
    useState("Starting map...");

  const [comparison, setComparison] =
    useState<SelectedArea[]>([]);
  const [topPriorities, setTopPriorities] =
    useState<PriorityArea[]>([]);

const [showTopPriorities, setShowTopPriorities] =
  useState(false);

  useEffect(() => {
    console.log(
      "1. ArizonaMap useEffect started"
    );

    console.log(
      "2. Map container:",
      mapContainer.current
    );

    if (!mapContainer.current) {
      console.error(
        "STOP: map container does not exist."
      );

      setMapStatus(
        "Map container unavailable"
      );

      return;
    }

    if (mapRef.current) {
      console.log(
        "Map already exists. Skipping initialization."
      );

      return;
    }

    console.log(
      "3. Creating MapLibre map..."
    );

    setMapStatus("Creating map...");

    let map: MapLibreMap;

    try {
      map = new Map({
        container: mapContainer.current,

        style: {
          version: 8,

          sources: {
            basemap: {
              type: "raster",

              tiles: [
                "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
              ],

              tileSize: 256,

              attribution:
                "© OpenStreetMap contributors",
            },
          },

          layers: [
            {
              id: "basemap",
              type: "raster",
              source: "basemap",

              paint: {
                "raster-opacity": 0.72,
                "raster-saturation": -0.25,
              },
            },
          ],
        },

        center: [-111.9, 34.25],
        zoom: 5.7,

        minZoom: 5,
        maxZoom: 14,
      });

      console.log(
        "4. Map object created:",
        map
      );

      setMapStatus(
        "Map object created..."
      );
    } catch (error) {
      console.error(
        "MAP CONSTRUCTOR FAILED:",
        error
      );

      setMapStatus(
        "Map initialization failed"
      );

      return;
    }

    mapRef.current = map;

    map.on("error", (event) => {
      console.error(
        "MAPLIBRE ERROR:",
        event.error
      );
    });

    map.on("style.load", () => {
      console.log(
        "5. MapLibre style loaded"
      );

      setMapStatus(
        "Base map loaded..."
      );
    });

    map.on("idle", () => {
      console.log(
        "MAPLIBRE IDLE"
      );
    });

    map.addControl(
      new NavigationControl({
        showCompass: false,
      }),
      "top-right"
    );

    map.on("load", async () => {
      console.log(
        "6. MAPLIBRE MAP LOADED"
      );

      setMapStatus(
        "Loading Arizona data..."
      );

      try {
        console.log(
          "7. Fetching Arizona GeoJSON..."
        );

        const response = await fetch(
          "/data/arizona_shadesignal_priority.geojson"
        );

        console.log(
          "8. Arizona GeoJSON HTTP status:",
          response.status
        );

        if (!response.ok) {
          throw new Error(
            `GeoJSON request failed: ${response.status}`
          );
        }

        const geojson =
          await response.json();

        console.log(
          "9. GeoJSON loaded."
        );

        console.log(
          "10. Number of features:",
          geojson.features?.length
        );

        if (
          !geojson.features ||
          geojson.features.length === 0
        ) {
          throw new Error(
            "Arizona GeoJSON contains no features."
          );
        }
        const priorityAreas: PriorityArea[] =
  geojson.features
    .map(
      (feature: {
        properties?: Record<string, unknown>;
      }) => {
        const p = feature.properties;

        if (!p) {
          return null;
        }

        const score = numberOrNull(
          p.priority_score
        );

        const rank = numberOrNull(
          p.priority_rank
        );

        if (
          score === null ||
          rank === null
        ) {
          return null;
        }

        return {
          geoid: String(
            p.GEOID ?? ""
          ),

          county: String(
            p.COUNTY ?? "Arizona"
          ),

          score,
          rank,
        };
      }
    )
    .filter(
      (
        area: PriorityArea | null
      ): area is PriorityArea =>
        area !== null
    )
    .sort(
      (a: PriorityArea, b: PriorityArea) =>
        a.rank - b.rank
    )
    .slice(0, 10);

setTopPriorities(priorityAreas);
        map.addSource(
          "arizona-tracts",
          {
            type: "geojson",
            data: geojson,
            generateId: true,
          }
        );

        console.log(
          "11. Arizona GeoJSON source added"
        );

        map.addLayer({
          id: "tract-fill",
          type: "fill",
          source: "arizona-tracts",

          paint: {
            "fill-color": [
              "interpolate",
              ["linear"],

              [
                "coalesce",
                ["get", "summer_lst_c"],
                35,
              ],

              35,
              "#e9f3cf",

              40,
              "#c8e68c",

              44,
              "#f3d46a",

              47,
              "#ef9857",

              50,
              "#cf4c3d",

              55,
              "#7f1d1d",
            ],

            "fill-opacity": 0.72,
          },
        });

        console.log(
          "12. Tract fill layer added"
        );

        map.addLayer({
          id: "tract-outline",
          type: "line",
          source: "arizona-tracts",

          paint: {
            "line-color":
              "rgba(255,255,255,0.82)",

            "line-width": [
              "interpolate",
              ["linear"],
              ["zoom"],

              5,
              0.25,

              10,
              1,
            ],
          },
        });

        console.log(
          "13. Tract outline layer added"
        );

        const bounds =
          new LngLatBounds();

        const addCoordinates = (
          coordinates: unknown
        ) => {
          if (
            !Array.isArray(coordinates)
          ) {
            return;
          }

          if (
            coordinates.length >= 2 &&
            typeof coordinates[0] ===
              "number" &&
            typeof coordinates[1] ===
              "number"
          ) {
            bounds.extend([
              coordinates[0],
              coordinates[1],
            ]);

            return;
          }

          coordinates.forEach(
            addCoordinates
          );
        };

        geojson.features.forEach(
          (feature: {
            geometry?: {
              coordinates?: unknown;
            };
          }) => {
            if (feature.geometry) {
              addCoordinates(
                feature.geometry
                  .coordinates
              );
            }
          }
        );

        console.log(
          "14. Arizona bounds:",
          bounds.toArray()
        );

        if (!bounds.isEmpty()) {
          const compactMap =
            map.getContainer().clientWidth <= 800;

          map.fitBounds(bounds, {
  padding: {
    top: 45,
    bottom: 45,
    left: compactMap ? 24 : 70,
    right: compactMap ? 24 : 420,
  },
  duration: 1000,
  maxZoom: 7.2,
}); 
        }

        setMapStatus("");

        console.log(
          "15. MAP SETUP COMPLETE"
        );

        map.on(
          "click",
          "tract-fill",
          (event) => {
            const feature =
              event.features?.[0];

            if (
              !feature?.properties
            ) {
              return;
            }

            const p =
              feature.properties;
setShowTopPriorities(false);
        setSelectedArea({
  geoid: String(
    p.GEOID ?? ""
  ),

  county: String(
    p.COUNTY ?? "Arizona"
  ),

  location: String(
    p.LOCATION ??
      "Selected Arizona census tract"
  ),

  canopy: numberOrNull(
    p.canopy_pct
  ),

  heat: numberOrNull(
    p.summer_lst_c
  ),

  svi: numberOrNull(
    p.svi
  ),

  priorityScore: numberOrNull(
    p.priority_score
  ),

  priorityRank: numberOrNull(
    p.priority_rank
  ),

  heatContribution: numberOrNull(
    p.heat_contribution
  ),

  canopyContribution: numberOrNull(
    p.canopy_contribution
  ),

  vulnerabilityContribution: numberOrNull(
    p.vulnerability_contribution
  ),
});
  
 }
        );

      

        map.on(
          "mouseenter",
          "tract-fill",
          () => {
            map.getCanvas().style.cursor =
              "pointer";
          }
        );

        map.on(
          "mouseleave",
          "tract-fill",
          () => {
            map.getCanvas().style.cursor =
              "";
          }
        );
      } catch (error) {
        console.error(
          "ARIZONA DATA/LAYER ERROR:",
          error
        );

        setMapStatus(
          "Arizona data could not be displayed"
        );
      }
    });

    return () => {
      console.log(
        "Removing MapLibre map"
      );

      map.remove();

      mapRef.current = null;
    };
  }, []);

  useEffect(() => {
    const map =
      mapRef.current;

    if (
      !map ||
      !map.isStyleLoaded() ||
      !map.getLayer("tract-fill")
    ) {
      return;
    }

    console.log(
      "Changing map view:",
      viewMode
    );

    if (viewMode === "heat") {
      map.setPaintProperty(
        "tract-fill",
        "fill-color",
        [
          "interpolate",
          ["linear"],

          [
            "coalesce",
            ["get", "summer_lst_c"],
            35,
          ],

          35,
          "#e9f3cf",

          40,
          "#c8e68c",

          44,
          "#f3d46a",

          47,
          "#ef9857",

          50,
          "#cf4c3d",

          55,
          "#7f1d1d",
        ]
      );
    }

    if (viewMode === "canopy") {
      map.setPaintProperty(
        "tract-fill",
        "fill-color",
        [
          "interpolate",
          ["linear"],

          [
            "coalesce",
            ["get", "canopy_pct"],
            0,
          ],

          0,
          "#eef1dc",

          2,
          "#d9e8a9",

          5,
          "#a8cf79",

          10,
          "#65a95c",

          20,
          "#2f7048",

          40,
          "#164735",
        ]
      );
    }

    if (
      viewMode ===
      "vulnerability"
    ) {
      map.setPaintProperty(
        "tract-fill",
        "fill-color",
        [
          "interpolate",
          ["linear"],

          [
            "coalesce",
            ["get", "svi"],
            0,
          ],

          0,
          "#e7f0dc",

          0.25,
          "#c8dda8",

          0.5,
          "#f0d36c",

          0.75,
          "#e98b55",

          1,
          "#a83e32",
        ]
      );
    }
    if (viewMode === "priority") {
  map.setPaintProperty(
    "tract-fill",
    "fill-color",
    [
      "interpolate",
      ["linear"],
      [
        "coalesce",
        ["get", "priority_score"],
        0,
      ],

      0,
      "#edf4df",

      0.2,
      "#d4e6a3",

      0.4,
      "#f0d36c",

      0.6,
      "#ee9958",

      0.8,
      "#d45443",

      1,
      "#7f1d1d",
    ]
  );
}
  }, [viewMode]);

  const interpretation =
    selectedArea
      ? getInterpretation(
          selectedArea
        )
      : [];
 const addToComparison = () => {
  if (!selectedArea) return;

  const alreadyAdded = comparison.some(
    (area) => area.geoid === selectedArea.geoid
  );

  if (alreadyAdded) {
    setSelectedArea(null);
    return;
  }

  if (comparison.length >= 3) {
    alert("You can compare up to 3 locations.");
    return;
  }

  setComparison([
    ...comparison,
    selectedArea,
  ]);

  // Close the details panel so another tract can be selected.
  setSelectedArea(null);
};
 

const removeFromComparison = (
  geoid: string
) => {
  setComparison(
    comparison.filter(
      (area) => area.geoid !== geoid
    )
  );
};
  return (
    <div className="arizonaMapShell">

      {/* MAP */}
      <div
        ref={mapContainer}
        className="arizonaMap"
      />


      {/* TEMPORARY DIAGNOSTIC */}
      {mapStatus && (
        <div
          style={{
            position: "absolute",
            top: 24,
            left: "50%",
            transform:
              "translateX(-50%)",
            zIndex: 50,
            background: "#b5f36b",
            color: "#101612",
            padding: "10px 16px",
            borderRadius: 999,
            fontSize: 11,
            fontWeight: 700,
            letterSpacing:
              "0.06em",
          }}
        >
          {mapStatus}
        </div>
      )}


      {/* DATA LABEL */}
      <div className="mapDataBadge">
        <span>
          REAL PUBLIC DATA
        </span>

        <strong>
          Arizona Screening Explorer
        </strong>
      </div>

      {viewMode === "priority" && (
  <>
        <button
  type="button"
  onClick={() =>
    setShowTopPriorities(
      !showTopPriorities
    )
  }
  style={{
    position: "absolute",
    top: 92,
    right: 24,
    zIndex: 20,
    border: "1px solid rgba(255,255,255,0.25)",
    borderRadius: 999,
    padding: "10px 16px",
    background: "#17231c",
    color: "#ffffff",
    fontSize: 11,
    fontWeight: 700,
    letterSpacing: "0.08em",
    cursor: "pointer",
  }}
>
  {showTopPriorities
    ? "CLOSE PRIORITIES"
    : "TOP PRIORITIES"}
</button>

{showTopPriorities && (
  <div
    style={{
      position: "absolute",
      top: 140,
      right: 24,
      zIndex: 20,
      width: 320,
      maxHeight: 480,
      overflowY: "auto",
      padding: 18,
      borderRadius: 18,
      background: "rgba(18, 30, 23, 0.96)",
      color: "#ffffff",
      boxShadow:
        "0 16px 40px rgba(0,0,0,0.28)",
    }}
      
  >
    <div
      style={{
        marginBottom: 14,
      }}
    >
      <strong
        style={{
          display: "block",
          fontSize: 13,
          letterSpacing: "0.08em",
        }}
      >
        TOP SCREENING PRIORITIES
      </strong>

      <small
        style={{
          opacity: 0.7,
        }}
      >
        Highest-ranked Arizona census tracts
      </small>
    </div>

    {topPriorities.map((area) => (
      <div
        key={area.geoid}
        style={{
          padding: "10px 0",
          borderTop:
            "1px solid rgba(255,255,255,0.12)",
        }}
      >
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            gap: 12,
          }}
        >
          <strong>
            #{area.rank.toFixed(0)}
          </strong>

          <strong>
            {area.score.toFixed(3)}
          </strong>
        </div>

        <div
          style={{
            marginTop: 3,
            fontSize: 12,
          }}
        >
          {area.county}
        </div>

        <small
          style={{
            opacity: 0.65,
          }}
        >
          GEOID {area.geoid}
        </small>
      </div>
    ))}

    <small
      style={{
        display: "block",
        marginTop: 14,
        lineHeight: 1.5,
        opacity: 0.65,
      }}
    >
      Screening priorities use 40% heat,
      30% canopy deficit, and 30% social
      vulnerability. Ranking does not constitute
      a planting recommendation.
    </small>
  </div>
)}
 </>
)}
      {/* MAP LEGEND */}
<div className="mapLegend">
  <span className="legendTitle">
    {viewMode === "heat" && "SUMMER SURFACE HEAT"}
    {viewMode === "canopy" && "TREE CANOPY"}
    {viewMode === "vulnerability" && "SOCIAL VULNERABILITY"}
    {viewMode === "priority" && "SCREENING PRIORITY"}
  </span>

  {viewMode === "heat" && (
    <>
      <div className="legendGradient heatGradient" />

      <div className="legendValues">
        <span>35°C</span>
        <span>40°C</span>
        <span>45°C</span>
        <span>50°C+</span>
      </div>

      <small>NASA MODIS · Summer 2023</small>
    </>
  )}

  {viewMode === "canopy" && (
    <>
      <div className="legendGradient canopyGradient" />

      <div className="legendValues">
        <span>0%</span>
        <span>5%</span>
        <span>20%</span>
        <span>40%+</span>
      </div>

      <small>USDA Forest Service · 2022</small>
    </>
  )}

  {viewMode === "vulnerability" && (
    <>
      <div className="legendGradient vulnerabilityGradient" />

      <div className="legendValues">
        <span>0</span>
        <span>0.25</span>
        <span>0.75</span>
        <span>1.0</span>
      </div>

      <small>CDC/ATSDR SVI · 2022</small>
    </>
  )}

  {viewMode === "priority" && (
  <>
    <div className="legendGradient priorityGradient" />

    <div className="legendValues">
      <span>0</span>
      <span>0.25</span>
      <span>0.50</span>
      <span>0.75</span>
      <span>1.0</span>
    </div>

    <small>
      Screening score · Heat 40% · Canopy 30% · SVI 30%
    </small>
  </>
)}
</div>
      {/* VIEW SWITCHER */}
      <div className="mapViewSwitcher">

        <span>VIEW BY</span>

        <div>
          <button
            className={
              viewMode === "heat"
                ? "active"
                : ""
            }
            onClick={() =>
              setViewMode("heat")
            }
          >
            HEAT
          </button>

          <button
            className={
              viewMode === "canopy"
                ? "active"
                : ""
            }
            onClick={() =>
              setViewMode("canopy")
            }
          >
            CANOPY
          </button>

          <button
            className={
              viewMode ===
              "vulnerability"
                ? "active"
                : ""
            }
            onClick={() =>
              setViewMode(
                "vulnerability"
              )
            }
          >
            VULNERABILITY
          </button>

        <button
  className={
    viewMode === "priority"
      ? "active"
      : ""
  }
  onClick={() =>
    setViewMode("priority")
  }
>
  PRIORITY
</button>
        </div>

      </div>


      {/* SELECTED LOCATION */}
      <AnimatePresence>

        {selectedArea && (

          <motion.div
            className="locationPanel"

            initial={{
              opacity: 0,
              x: 45,
            }}

            animate={{
              opacity: 1,
              x: 0,
            }}

            exit={{
              opacity: 0,
              x: 45,
            }}

            transition={{
              duration: 0.35,
              ease: [
                0.16,
                1,
                0.3,
                1,
              ],
            }}
          >

            <div className="locationLabel">
              CANDIDATE LOCATION
            </div>


            <div className="locationHeader">

              <div>
                <span>
                  CENSUS TRACT
                </span>

                <strong>
                  {
                    selectedArea.geoid
                  }
                </strong>

                <small>
                  {
                    selectedArea.county
                  }
                </small>
              </div>


              <button
                className="panelClose"

                onClick={() =>
                  setSelectedArea(
                    null
                  )
                }

                aria-label="Close location details"
              >
                ×
              </button>

            </div>


            {/* HEAT */}
            <div className="indicatorBlock">

              <span>
                SUMMER SURFACE HEAT
              </span>

              <strong>
                {selectedArea.heat !==
                null
                  ? `${selectedArea.heat.toFixed(
                      1
                    )}°C`
                  : "Data unavailable"}
              </strong>

              <small>
                NASA MODIS ·
                May–Sep 2023
              </small>

            </div>


            {/* CANOPY */}
            <div className="indicatorBlock">

              <span>
                TREE CANOPY
              </span>

              <strong>
                {selectedArea.canopy !==
                null
                  ? `${selectedArea.canopy.toFixed(
                      2
                    )}%`
                  : "Data unavailable"}
              </strong>

              <small>
                USDA Forest Service ·
                2022
              </small>

            </div>


            {/* SVI */}
            <div className="indicatorBlock">

              <span>
                SOCIAL VULNERABILITY
              </span>

              <strong>
                {selectedArea.svi !==
                null
                  ? selectedArea.svi.toFixed(
                      3
                    )
                  : "Data unavailable"}
              </strong>

              <small>
                CDC/ATSDR SVI ·
                2022
              </small>

            </div>

        {viewMode === "priority" && (
  <>
          {/* PRIORITY SCORE */}
<div className="indicatorBlock">
  <span>
    SCREENING PRIORITY
  </span>

  <strong>
    {selectedArea.priorityScore !== null
      ? selectedArea.priorityScore.toFixed(3)
      : "Data unavailable"}
  </strong>

  <small>
    {selectedArea.priorityRank !== null
      ? `Statewide rank #${selectedArea.priorityRank.toFixed(0)} of 1,711 scored tracts`
      : "Rank unavailable"}
  </small>
</div>
{/* PRIORITY EXPLANATION */}
{selectedArea.priorityScore !== null && (
  <div className="interpretation">
    <span>
      WHY THIS SCORE?
    </span>

    <ul>
      <li>
        Heat contribution:{" "}
        {selectedArea.heatContribution !== null
          ? selectedArea.heatContribution.toFixed(3)
          : "N/A"}
        {" "}· weight 40%
      </li>

      <li>
        Canopy-deficit contribution:{" "}
        {selectedArea.canopyContribution !== null
          ? selectedArea.canopyContribution.toFixed(3)
          : "N/A"}
        {" "}· weight 30%
      </li>

      <li>
        Vulnerability contribution:{" "}
        {selectedArea.vulnerabilityContribution !== null
          ? selectedArea.vulnerabilityContribution.toFixed(3)
          : "N/A"}
        {" "}· weight 30%
      </li>
    </ul>

    <small>
      Contributions sum to the screening priority score.
    </small>
  </div>
    )}
  </>
)}
            {/* COVERAGE */}
            <div className="coverageBlock">

              <span>
                DATA COVERAGE
              </span>

              <strong>
                {getCoverage(
                  selectedArea
                )}{" "}
                / 3
              </strong>

              <small>
                indicators available
              </small>

            </div>


            {/* INTERPRETATION */}
            <div className="interpretation">

              <span>
                WHY INVESTIGATE?
              </span>

              <ul>
                {interpretation.map(
                  (item) => (
                    <li key={item}>
                      {item}
                    </li>
                  )
                )}
              </ul>

            </div>


            {/* VERIFICATION */}
            <div className="verification">

              <span>
                VERIFY BEFORE PLANTING
              </span>

              <div className="verificationTags">
                <small>
                  Ownership
                </small>

                <small>
                  Irrigation
                </small>

                <small>
                  Utilities
                </small>

                <small>
                  Species suitability
                </small>

                <small>
                  Infrastructure
                </small>

                <small>
                  Local priorities
                </small>
              </div>

            </div>


           <button
  className="compareButton"
  type="button"
  onClick={addToComparison}
>
  {comparison.some(
    (area) => area.geoid === selectedArea.geoid
  )
    ? "ADDED TO COMPARISON"
    : "ADD TO COMPARISON"}

  <span>
    {comparison.some(
      (area) => area.geoid === selectedArea.geoid
    )
      ? "✓"
      : "+"}
  </span>
</button>

          </motion.div>

        )}

      </AnimatePresence>
    <AnimatePresence>
  {comparison.length > 0 && (
    <motion.div
      className="comparisonTray"
      initial={{ opacity: 0, y: 30 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: 30 }}
    >
      <div className="comparisonTrayHeader">
        <div>
          <span>CANDIDATE COMPARISON</span>

          <strong>
            {comparison.length} / 3 selected
          </strong>
        </div>

        <button
          onClick={() =>
            setComparison([])
          }
        >
          CLEAR
        </button>
      </div>

      <div className="comparisonLocations">
        {comparison.map((area) => (
          <div
            className="comparisonLocation"
            key={area.geoid}
          >
            <button
              className="comparisonRemove"
              onClick={() =>
                removeFromComparison(
                  area.geoid
                )
              }
              aria-label="Remove location"
            >
              ×
            </button>

            <span>
              {area.county}
            </span>

            <strong>
              {area.geoid}
            </strong>

            <div>
              <small>HEAT</small>

              <b>
                {area.heat !== null
                  ? `${area.heat.toFixed(1)}°C`
                  : "N/A"}
              </b>
            </div>

            <div>
              <small>CANOPY</small>

              <b>
                {area.canopy !== null
                  ? `${area.canopy.toFixed(2)}%`
                  : "N/A"}
              </b>
            </div>

            <div>
              <small>SVI</small>

              <b>
                {area.svi !== null
                  ? area.svi.toFixed(3)
                  : "N/A"}
              </b>
            </div>
            <div>
  <small>PRIORITY</small>

  <b>
    {area.priorityScore !== null
      ? area.priorityScore.toFixed(3)
      : "N/A"}
  </b>
</div>

<div>
  <small>RANK</small>

  <b>
    {area.priorityRank !== null
      ? `#${area.priorityRank.toFixed(0)}`
      : "N/A"}
  </b>
</div>
          </div>
        ))}
      </div>
    </motion.div>
  )}
</AnimatePresence>
    </div>
  );
}

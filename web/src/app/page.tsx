"use client";

import { motion } from "motion/react";
import { ArrowDown, Database, MapPin } from "lucide-react";
import ArizonaMap from "@/components/ArizonaMap";

export default function Home() {
  return (
    <main className="site">

      {/* NAVIGATION */}
      <nav className="nav">
        <a className="brand" href="#">
          ShadeSignal
        </a>

        <div className="navLinks">
          <a href="#explore">Explore</a>
          <a href="#research">Method</a>
          <a href="#data">Data</a>
        </div>

        <div className="navTag">
          <span className="statusDot" />
          Arizona · Public Data
        </div>
      </nav>


      {/* HERO */}
      <section className="hero">
        <motion.div
          className="heroEyebrow"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7 }}
        >
          URBAN HEAT · TREE CANOPY · SOCIAL VULNERABILITY
        </motion.div>

        <motion.h1
          initial={{ opacity: 0, y: 50 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{
            duration: 0.9,
            delay: 0.1,
            ease: [0.16, 1, 0.3, 1],
          }}
        >
          WHERE SHOULD
          <br />
          SHADE BE
          <br />
          INVESTIGATED?
        </motion.h1>

        <motion.div
          className="heroBottom"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 1, delay: 0.65 }}
        >
          <p>
            Screen Arizona census tracts using real public data on
            summer surface heat, tree canopy, and social vulnerability
            to identify locations that may merit further investigation.
          </p>

          <a className="exploreButton" href="#explore">
            Explore Arizona
            <ArrowDown size={18} />
          </a>
        </motion.div>

        <motion.div
          className="screeningNote"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.9 }}
        >
          SCREENING &amp; DISCUSSION TOOL
          <span>•</span>
          NOT A TREE-PLANTING PRESCRIPTION
        </motion.div>

        <motion.div
          className="heroMeta"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1 }}
        >
          <div>
            <MapPin size={16} />
            Arizona
          </div>

          <div>
            <Database size={16} />
            USDA · NASA · CDC/ATSDR
          </div>
        </motion.div>
      </section>


      {/* TRANSITION */}
      <section className="statement">
        <motion.p
          initial={{ opacity: 0.2 }}
          whileInView={{ opacity: 1 }}
          viewport={{ once: true, amount: 0.6 }}
          transition={{ duration: 1 }}
        >
          Heat, canopy, and vulnerability
          <br />
          do not follow the same geography.
        </motion.p>
      </section>


      {/* ARIZONA EXPLORER */}
      <section id="explore" className="exploreSection">
        <div className="sectionHeader">
          <div>
            <span>01 / EXPLORE</span>
            <h2>Screen candidate locations.</h2>
          </div>

          <p>
            Compare summer surface heat, tree canopy, and social
            vulnerability, or switch to the optional weighted screening
            score. Select a tract to inspect its values, data coverage,
            and sources. Score assumptions and weights are explained below.
          </p>
        </div>

        <ArizonaMap />

        <div className="mapFootnote">
          <span>REAL PUBLIC DATA</span>
          <span>
            USDA Forest Service · NASA MODIS · CDC/ATSDR
          </span>
        </div>
      </section>


      {/* METHOD */}
      <section id="research" className="researchSection">
        <div className="researchIntro">
          <span className="sectionNumber">
            02 / METHOD
          </span>

          <motion.h2
            initial={{ opacity: 0, y: 40 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, amount: 0.3 }}
            transition={{ duration: 0.7 }}
          >
            From public data
            <br />
            to screening.
          </motion.h2>

          <p>
            ShadeSignal combines three independent public datasets
            on a common census-tract geography. The indicators help
            surface candidate locations for further investigation;
            they do not determine where trees must be planted.
          </p>
        </div>


        <div className="researchFlow">
          {[
            {
              number: "01",
              title: "Geography",
              text:
                "Arizona census tracts provide the common spatial unit for comparing indicators.",
            },
            {
              number: "02",
              title: "Heat",
              text:
                "NASA MODIS observations are quality filtered and summarized into summer daytime land-surface temperature.",
            },
            {
              number: "03",
              title: "Canopy",
              text:
                "USDA Forest Service tree-canopy data are aggregated to each Arizona census tract.",
            },
            {
              number: "04",
              title: "Vulnerability",
              text:
                "CDC/ATSDR Social Vulnerability Index provides tract-level relative social vulnerability.",
            },
            {
              number: "05",
              title: "Screen",
              text:
                "The indicators are viewed together to identify candidate locations that may warrant deeper investigation.",
            },
          ].map((step, index) => (
            <motion.div
              className="researchStep"
              key={step.number}
              initial={{ opacity: 0.15, y: 40 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, amount: 0.55 }}
              transition={{
                duration: 0.6,
                delay: index * 0.08,
              }}
            >
              <div className="stepTop">
                <span>{step.number}</span>

                {index < 4 && (
                  <span className="stepArrow">→</span>
                )}
              </div>

              <h3>{step.title}</h3>
              <p>{step.text}</p>
            </motion.div>
          ))}
        </div>


        {/* METHOD NOTE */}
        <div className="pinnPanel">
          <motion.div
            className="pinnTitle"
            initial={{ opacity: 0, x: -30 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.6 }}
          >
            <span>METHOD NOTE</span>
            <h3>What does ShadeSignal tell us?</h3>
          </motion.div>

          <motion.div
            className="pinnExplanation"
            initial={{ opacity: 0, y: 25 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.7 }}
          >
            <p>
              ShadeSignal is a screening tool. Higher surface heat,
              lower tree canopy, and higher relative social
              vulnerability can provide evidence that a location
              deserves closer investigation.
            </p>

            <p>
              The explorer also includes an optional screening score.
              It min-max normalizes heat (higher is more), canopy
              deficit (lower canopy is more), and SVI (higher is more)
              across Arizona tracts with all three values, then combines
              them with visible weights: 40%, 30%, and 30%. The score is
              a transparent way to compare this dataset, not a validated
              measure of need or a planting recommendation.
            </p>

            <p>
              Tracts missing any of the three inputs are left unscored.
              Because the values are normalized against the statewide
              dataset, scores and ranks can change when source data or
              the set of scored tracts changes. The map keeps the
              underlying indicators available for independent review.
            </p>

            <div className="researchNotice">
              A candidate location still requires local verification
              of ownership, irrigation, utilities, infrastructure,
              species suitability, and community priorities.
            </div>
          </motion.div>
        </div>
      </section>


      {/* DATA */}
      <section id="data" className="dataSection">
        <div className="dataIntro">
          <span>03 / DATA</span>

          <motion.h2
            initial={{ opacity: 0, y: 35 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.7 }}
          >
            Built on
            <br />
            transparent sources.
          </motion.h2>

          <p>
            Every core indicator shown in the Arizona explorer
            comes from a public dataset. ShadeSignal documents the
            source, year, meaning, and limitations of each indicator.
          </p>
        </div>


        <div className="dataGrid">

          {/* CANOPY */}
          <motion.div
            className="dataCard"
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
          >
            <span className="dataType">
              TREE CANOPY
            </span>

            <h3>USDA Tree Canopy Cover</h3>

            <p>
              Tree-canopy percentage derived from USDA Forest
              Service public geospatial data and aggregated to
              Arizona census tracts.
            </p>

            <div className="dataMeta">
              <div>
                <span>Provider</span>
                <strong>USDA Forest Service</strong>
              </div>

              <div>
                <span>Year</span>
                <strong>2022</strong>
              </div>

              <div>
                <span>Indicator</span>
                <strong>Canopy %</strong>
              </div>

              <div>
                <span>Coverage</span>
                <strong>Arizona</strong>
              </div>
            </div>

            <a className="sourceLink" href="https://imagery.geoplatform.gov/iipp/rest/services/Vegetation/USFS_EDW_NLCD_TCC_CONUS/ImageServer" target="_blank" rel="noreferrer">
              View USDA canopy data service <span aria-hidden="true">↗</span>
            </a>
          </motion.div>


          {/* HEAT */}
          <motion.div
            className="dataCard"
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.08 }}
          >
            <span className="dataType">
              SURFACE HEAT
            </span>

            <h3>NASA MODIS LST</h3>

            <p>
              Quality-controlled daytime satellite land-surface
              temperature observations summarized across the
              Arizona summer period.
            </p>

            <div className="dataMeta">
              <div>
                <span>Provider</span>
                <strong>NASA MODIS</strong>
              </div>

              <div>
                <span>Period</span>
                <strong>May–Sep 2023</strong>
              </div>

              <div>
                <span>Product</span>
                <strong>MOD11A2.061</strong>
              </div>

              <div>
                <span>Resolution</span>
                <strong>1 km</strong>
              </div>
            </div>

            <a className="sourceLink" href="https://lpdaac.usgs.gov/products/mod11a2v061/" target="_blank" rel="noreferrer">
              View NASA MODIS product details <span aria-hidden="true">↗</span>
            </a>
          </motion.div>


          {/* SVI */}
          <motion.div
            className="dataCard"
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.16 }}
          >
            <span className="dataType">
              SOCIAL VULNERABILITY
            </span>

            <h3>CDC/ATSDR SVI</h3>

            <p>
              Census-tract relative social vulnerability represented
              by the CDC/ATSDR overall Social Vulnerability Index.
            </p>

            <div className="dataMeta">
              <div>
                <span>Provider</span>
                <strong>CDC / ATSDR</strong>
              </div>

              <div>
                <span>Year</span>
                <strong>2022</strong>
              </div>

              <div>
                <span>Field</span>
                <strong>RPL_THEMES</strong>
              </div>

              <div>
                <span>Range</span>
                <strong>0–1</strong>
              </div>
            </div>

            <a className="sourceLink" href="https://www.atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html" target="_blank" rel="noreferrer">
              View CDC/ATSDR SVI documentation <span aria-hidden="true">↗</span>
            </a>
          </motion.div>

        </div>


        {/* DATA DISTINCTION */}
        <div className="dataBoundary">
          <span>IMPORTANT DISTINCTION</span>

          <p>
            Surface heat represents satellite-derived land-surface
            temperature, not ambient air temperature. Social
            vulnerability is a relative census-tract index. Tree
            canopy is a remotely sensed canopy estimate. These
            indicators support screening and comparison, not an
            automatic planting decision.
          </p>
        </div>


        {/* FOOTER */}
        <footer className="footer">
          <div>
            <strong>ShadeSignal</strong>
            <span>
              Arizona shade-screening explorer
            </span>
            <a href="https://github.com/lakshanganapathy/shadesignal" target="_blank" rel="noreferrer">
              Source code
            </a>
          </div>

          <div>
            <span>Real public data.</span>
            <span>Transparent methods.</span>
            <span>Field verification required.</span>
            <a href="https://github.com/lakshanganapathy/shadesignal/issues/new" target="_blank" rel="noreferrer">
              Send feedback
            </a>
          </div>
        </footer>

      </section>

    </main>
  );
}

"""
market_context.py
------------------
Supplementary sector-wide analytical layers requested on top of the core
value-chain dashboard: (1) a valuation & ownership framework, and (2) a
currency / input-cost / competitive-regulatory risk-factor layer.

Kept in a separate module from data_config.py on purpose -- these are
overlays that apply ACROSS companies (a sensitivity lens), not per-company
facts like financial_snapshot. Splitting them out keeps data_config.py
focused on "what is the value chain" and this file focused on "what could
move the whole board at once."

DATA PROVENANCE: same standard as data_config.py -- every figure below is
from a live web search pass (see each item's "source"/"url"), not invented.
Where this pass could not verify a specific company's valuation/ownership
numbers, that company is simply absent from VALUATION_FRAMEWORK's
company_snapshots list rather than filled with a guess -- see the
"coverage_note" field for what to do about that gap.
"""

# ---------------------------------------------------------------------------
# Valuation & Ownership
# ---------------------------------------------------------------------------

VALUATION_FRAMEWORK = {
    "coverage_note": (
        "This is a framework plus verified spot-checks, not a full comps table. "
        "A live company-by-company P/E and EV/EBITDA grid for all constituents "
        "needs a paid data feed (Screener.in, Trendlyne, or a Bloomberg/Refinitiv "
        "terminal) refreshed daily -- price moves make any manually-researched "
        "multiple stale within days. What follows is real and current as of this "
        "research pass, but treat the un-covered names as 'needs a fresh pull', "
        "not as 'fairly valued by omission'."
    ),
    "sector_benchmarks": [
        {
            "metric": "EV/EBITDA -- Indian renewable utilities/IPPs (reasonable range)",
            "value": "15-25x; above 30x needs strong growth justification",
            "source": "Wright Research", "date": "2026-04-10",
            "url": "https://www.wrightresearch.in/blog/green-energy-stocks-india/",
            "note": "EV/EBITDA is the more meaningful yardstick than P/E for capital-intensive "
                    "capacity owners (Adani Green, Tata Power, JSW Energy, Torrent Power, ACME "
                    "Solar) since heavy depreciation on new capacity distorts reported PAT.",
        },
        {
            "metric": "Global renewable-energy public comps -- EV/EBITDA spread",
            "value": "5.2x (Brookfield Renewable, diversified asset owner) to 60.2x (GE Vernova, "
                     "equipment maker); NextEra Energy 18.3x, Iberdrola 10.9x, Vestas 9.1x, "
                     "Ørsted 9.0x",
            "source": "Phoenix Strategy Group", "date": "2026-03-27",
            "url": "https://www.phoenixstrategy.group/blog/largest-renewable-energy-public-comps-by-multiples",
            "note": "Useful context for how much premium the market pays for revenue stability "
                    "(long-tenor PPAs) vs. equipment/technology exposure -- India's IPPs sit "
                    "structurally closer to the asset-owner end of this spectrum than the "
                    "equipment-maker end, which argues for discipline on paying up for growth.",
        },
        {
            "metric": "Global Renewable Energy Services & Equipment industry -- cap-weighted",
            "value": "22.43x trailing P/E, 8.13x EV/EBITDA, 1.15x sales, 2.59x P/B "
                     "(vs. its own 5-year average P/E of 81.4x -- currently cheap to its history)",
            "source": "CSIMarket", "date": "Q1 2026",
            "url": "https://csimarket.com/Industry/industry_valuation_ttm.php?ind=605",
            "note": "Company-level median (~12.9x P/E) sits well below the cap-weighted figure, "
                    "meaning a handful of large names pull the headline multiple up -- don't "
                    "anchor a small/mid-cap name's 'fair' multiple to the index-level number.",
        },
    ],
    "company_snapshots": [
        {
            "company_id": "IREDA",
            "as_of": "2026-08-05",
            "pe": 17.23, "pb": 2.40,
            "market_cap_cr": 33851,
            "promoter_pct": 71.75, "fii_pct": 2.48, "dii_pct": 2.40, "public_pct": 23.35,
            "trend_note": "Trailing P/E has compressed from the ~18x level analysts were using "
                          "for FY27 target-setting in May 2026 as the stock corrected from the "
                          "₹158-233 range -- a name where the financing-growth story (loan book "
                          "+22% YoY) and the market's near-term rate-cycle worry are pulling the "
                          "multiple in opposite directions.",
            "source": "MoneyWorks4Me / Bajaj Finserv", 
            "url": "https://www.moneyworks4me.com/indianstocks/small-cap/bfsi/finance-nbfc/indian-ren-energy/company-info",
        },
        {
            "company_id": "PREMIER",
            "as_of": "2026-03-31",
            "pe": None, "pb": None, "market_cap_cr": None,
            "promoter_pct": None,
            "fii_pct": 5.72, "fii_pct_prior": 4.23, "fii_pct_prior_date": "2025-09-30",
            "dii_pct": 13.69, "dii_pct_prior": 13.26, "dii_pct_prior_date": "2025-09-30",
            "trend_note": "FII stake rose from 4.23% (Sep-25) to 5.72% (Mar-26) -- a meaningful, "
                          "consistent climb, with the sharpest jump in the March quarter. DII "
                          "holding dipped in December then recovered to a new high (13.69%) in "
                          "March. Read together: genuine, broadening institutional accumulation, "
                          "not a single fund's one-off trade.",
            "source": "Equitymaster", "date": "2026-05-06",
            "url": "https://www.equitymaster.com/detail.asp?date=05%2F06%2F2026&story=4&title=4-Green-Energy-Stocks-Where-FIIs-and-DIIs-Bought-Stake",
        },
        {
            "company_id": "ADANIGREEN",
            "as_of": "2026-06-30",
            "pe": None, "pb": None, "market_cap_cr": None,
            "promoter_pct": 62.43, "promoter_pct_prior": 62.44, "promoter_pct_prior_date": "2026-03-31",
            "public_pct": 20.90, "public_pct_prior": 21.92,
            "trend_note": "Promoter stake essentially flat (62.43% vs 62.44%) -- no material "
                          "promoter selling. Notable: a related Adani entity (Adani Infra) bought "
                          "1.70 crore shares via an on-market bulk deal on 3 Aug 2026 at ₹1,400/"
                          "share, alongside rising FII/DII participation through the June quarter. "
                          "Separately, Simply Wall St's DCF-model analyst consensus fair value was "
                          "revised up from ₹1,350 to ₹1,570 around the same period -- directionally "
                          "consistent with the insider-linked buying, though a single model's fair "
                          "value estimate shouldn't be treated as a price target.",
            "source": "DSIJ", "date": "2026-08-04",
            "url": "https://insights.dsij.in/dsijarticledetail/fii-dii-stake-increases-adani-infra-acquires-170-crore-shares-in-adani-green-energy-through-rs-2380-crore-bulk-deal-check-details-58760",
        },
        {
            "company_id": "TORRENT",
            "as_of": "2026-03-31",
            "pe": None, "pb": None, "market_cap_cr": None,
            "net_debt_to_equity": 0.67, "net_debt_to_ebitda": 2.06,
            "trend_note": "Among the most conservatively levered names in this grid (net debt/"
                          "EBITDA 2.06x vs. IPP peers running meaningfully higher) -- balance-sheet "
                          "quality is a genuine differentiator here, even though the Q4 FY26 "
                          "profit print itself was weak (see company detail).",
            "source": "SolarQuarter", "date": "2026-05-13",
            "url": "https://solarquarter.com/2026/05/13/torrent-power-limited-reports-fy26-results-announces-expansion-across-renewable-thermal-and-storage-energy-segments/",
        },
    ],
    "sector_wide_ownership_note": (
        "Multiple independent trackers flagged broad-based FII/DII accumulation across clean-"
        "energy small/mid-caps through Q4 FY26 (e.g. Inox Green Energy named alongside Premier "
        "Energies in separate institutional-buying screens) -- consistent with the sector-level "
        "'Accumulate' stance, but this is a pattern observation from screener-style sources, not "
        "a verified holding-by-holding table. Treat it as corroborating context, not as a scored "
        "input."
    ),
}

# ---------------------------------------------------------------------------
# Risk Factors: Currency, Input Costs & Competitive/Regulatory Landscape
# ---------------------------------------------------------------------------
# Framed as SENSITIVITIES (which way is the wind blowing, and for whom) rather
# than forced onto the company 6-level scale -- these are cross-cutting macro
# forces, not judgments about any single name's execution.

RISK_FACTORS = {
    "currency_and_rates": {
        "title": "Currency & Interest Rate Sensitivity",
        "as_of": "2026-08-07",
        "read": "Net headwind for import-dependent capex, mildly supportive for exporters",
        "data_points": [
            {
                "label": "USD/INR spot",
                "value": "~95.2 (RBI reference rate, 7 Aug 2026); all-time high 96.84 on 20 May 2026",
                "source": "CEIC / RBI", "url": "https://www.ceicdata.com/en/india/foreign-exchange-rate-reserve-bank-of-india/foreign-exchange-rate-rbi-reference-rate-us-dollars",
            },
            {
                "label": "RBI repo rate",
                "value": "5.25%, held for a third straight meeting (5 June 2026), neutral stance; "
                         "FY27 inflation revised up to ~5.1%, GDP growth guidance trimmed to 6.6%",
                "source": "XBTFX / multiple", "url": "https://xbtfx.com/blog/usd-to-inr-forecast-rupee-outlook/",
            },
            {
                "label": "RBI rupee-defense measures (June 2026)",
                "value": "FX-hedging cost subsidies for banks raising FCNR(B) deposits, concessional "
                         "swap facility for PSU external commercial borrowings, capital-gains/interest "
                         "tax removed for foreign investors in government securities (retrospective "
                         "from 1 Apr 2026)",
                "source": "MUFG Research", "url": "https://www.mufgresearch.com/fx/india-shoring-up-the-indian-rupee-rbi-june-2026-measures-8-june-2026/",
            },
        ],
        "sector_impact": (
            "A weaker, near-record-low rupee raises the landed cost of imported cells, inverters, "
            "trackers, and BESS cells for every capex-heavy IPP and EPC in this dashboard -- "
            "Adani Green, Tata Power, NTPC Green, JSW Energy, Torrent Power, ACME Solar all carry "
            "meaningful import content in their under-construction pipelines even as domestic "
            "cell/module capacity scales. The flip side: a weaker rupee modestly helps INR-cost, "
            "USD-revenue exporters (Waaree's export book), though that's largely swamped by the "
            "separate US anti-dumping/countervailing duty overhang on India-origin modules (see "
            "competitive_landscape below). On rates, a hold-with-neutral-bias RBI is a wash for "
            "now, but IREDA/PFC/REC's spread economics and every IPP's project-level cost of debt "
            "are directly exposed if the 'higher for longer' scenario some banks are flagging plays "
            "out."
        ),
    },
    "input_costs": {
        "title": "Input Cost Trends (Polysilicon, Modules, Steel/BOS)",
        "as_of": "2026-05-15",
        "read": "Falling global input costs, but a double-edged sword for domestic manufacturers",
        "data_points": [
            {
                "label": "China polysilicon price",
                "value": "Down >13% YTD to ~CNY 46/kg (China Mono Premium, mid-March 2026); some "
                         "buyers negotiating toward CNY 40/kg -- below CPIA's own ~CNY 54/kg cost "
                         "estimate, i.e. below-cost selling",
                "source": "pv magazine (OPIS data)", "url": "https://www.pv-magazine-india.com/2026/03/13/china-polysilicon-prices-fall-over-13-year-to-date-as-below-cost-selling-persists/",
            },
            {
                "label": "Global polysilicon oversupply",
                "value": "Inventory >570,000 metric tons in early 2026 (InfoLink) -- equivalent to "
                         "~300 GW of latent module supply against ~650 GW of global demand",
                "source": "SurgePV", "url": "https://www.surgepv.com/blog/solar-supply-chain-trends-2026",
            },
            {
                "label": "India Basic Customs Duty (BCD) on modules/cells",
                "value": "Cut from 40%/25% to 20%/20% in the Union Budget 2025, effective 2 Feb 2025 "
                         "(plus a 20%/7.5% Agriculture Infrastructure cess on top)",
                "source": "SurgePV", "url": "https://www.surgepv.com/solar-compliance/global/import-duty-rates",
            },
        ],
        "sector_impact": (
            "This is genuinely two-sided. Cheaper global polysilicon lowers input costs for "
            "domestic cell/module makers (Waaree, Premier Energies, Emmvee, Vikram Solar, Saatvik "
            "Green, Websol) IF they can source it -- but the same oversupply, combined with India's "
            "own BCD cut from 40% to 20%, also makes cheap Chinese finished modules more able to "
            "undercut domestic ALMM-listed production on landed price. The ALMM policy still "
            "requires government/PSU-linked projects to buy domestic, which insulates a meaningful "
            "share of demand -- but the reduced tariff wall is a real, underappreciated erosion of "
            "the protection that underpinned the manufacturing-scale-up investment thesis through "
            "2024-25. Watch whether the government revisits BCD levels if landed Chinese pricing "
            "keeps falling."
        ),
    },
    "competitive_landscape": {
        "title": "Competitive & Regulatory Landscape Depth",
        "as_of": "2026-07",
        "read": "Structural tailwinds intact; two specific overhangs and one governance case study",
        "data_points": [
            {
                "label": "US anti-dumping / countervailing duties on India-origin cells & modules",
                "value": "Preliminary ~123% AD / ~126% CVD rates (per earlier research pass); US "
                         "Section 201 safeguard tariff itself expired Feb 2026 after 8 years, but "
                         "Section 301 tariffs and country-specific AD/CVD orders remain the binding "
                         "constraint on Indian exporters",
                "source": "SurgePV", "url": "https://www.surgepv.com/solar-compliance/global/import-duty-rates",
            },
            {
                "label": "ALMM depth vs. import competition",
                "value": "~144 GW/annum List-I module capacity enlisted, but India's own BCD cut "
                         "(40%→20%) partially offsets the protective effect just as capacity scales",
                "source": "PIB / SurgePV (cross-referenced)", "url": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2209478&reg=3&lang=1",
            },
            {
                "label": "State-level RPO enforcement variance",
                "value": "Renewable Purchase Obligation compliance and penalty enforcement continues "
                         "to vary materially by state electricity regulatory commission -- a "
                         "structural demand-visibility risk this research pass could not fully "
                         "quantify state-by-state",
                "source": "General sector knowledge -- flagged as needing state-SERC-level research",
                "url": None,
            },
        ],
        "sector_impact": (
            "Structural demand growth is not in question, but the protective moat around it is "
            "thinner than the ALMM headline capacity number suggests -- the BCD cut and global "
            "polysilicon oversupply both chip away at domestic manufacturers' pricing edge at the "
            "same time exporters face a near-prohibitive US tariff wall. State-level RPO enforcement "
            "variance is the least-quantified risk in this whole dashboard and worth a dedicated "
            "follow-up pass if you're underwriting demand visibility for a specific developer."
        ),
        "governance_case_study": {
            "company": "Gensol Engineering (solar EPC + EV leasing) -- NOT included in this "
                       "dashboard's company universe",
            "summary": (
                "Deliberately excluded, not an oversight. SEBI's April 2025 interim order found "
                "prima facie fraudulent diversion of ~₹263 crore+ of IREDA/PFC loan proceeds by "
                "promoters Anmol and Puneet Singh Jaggi -- including forged 'no-default' lender "
                "letters -- and barred them from directorships and market access; SAT declined "
                "interim relief in mid-2025. As recently as this year, IREDA formally classified "
                "~₹673 crore of Gensol-linked loans as fraud and reported it to the RBI (already "
                "~85% provisioned). The stock lost ~85% of its value within three months of the "
                "SEBI order. This is the clearest live example in the sector of why the 'Enablers' "
                "layer's lending discipline matters as much as developers' headline capacity "
                "numbers -- and a useful due-diligence reminder when a small/mid-cap EPC name's "
                "growth story looks unusually clean."
            ),
            "source": "SEBI order coverage / Business Standard / Whalesbook",
            "url": "https://www.business-standard.com/markets/news/sebi-confirms-ban-on-gensol-jaggi-brothers-in-fund-diversion-case-125073001584_1.html",
        },
    },
}

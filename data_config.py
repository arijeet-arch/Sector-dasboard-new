"""
data_config.py
---------------
Central, swappable configuration for the Sector Intelligence Dashboard.

Everything sector-specific lives in ONE dictionary: SECTOR_CONFIG.
To point this whole app at a different sector (e.g. Indian Pharma, EV
value chain, Specialty Chemicals), duplicate this file, change the values
below, and keep the same keys/shape. app.py never hard-codes sector logic --
it only reads from this file. See README.md, section "Adapting to a new
sector" for the step-by-step guide.

DATA PROVENANCE
---------------
The figures below are REAL, sourced from company FY26 results, MNRE/PIB/SECI/
IREDA/PFC/REC disclosures, and the Union Budget 2026-27, gathered via live web
search across two research passes (July 2026: original 15-company build;
August 2026: expansion to 23 companies plus the valuation/ownership and
currency/input-cost/competitive-landscape layers in market_context.py). See
the "sources" block and each item's "source" field for direct links. This is
a SEED dataset for a working demo, not a live feed -- company fundamentals
move every quarter, so treat scores/financials as a snapshot as of the
"last_deep_research" date below, and refresh before using this for real
client-facing advice. Constituents flagged data_confidence="moderate" or
"low" (Sterling & Wilson RE, ReNew Energy Global, Emmvee -- ticker/listing
unconfirmed) are surfaced visibly in the app rather than silently guessed.
Gensol Engineering was deliberately researched and excluded -- see
market_context.py's RISK_FACTORS["competitive_landscape"]["governance_case_study"].
"""

from datetime import datetime

# ---------------------------------------------------------------------------
# Top-of-dashboard synthesis (updated by the "Refresh" flow / by re-running
# the research step manually -- see README for the agentic upgrade path)
# ---------------------------------------------------------------------------

TOP_LEVEL = {
    "sector_name": "Indian Renewable Energy (Solar + Wind + Green Hydrogen Value Chain)",
    "last_deep_research": "2026-08-08",
    "overall_score": 1,          # +1 Mildly Bullish, computed from 22 investable constituents (excl. SECI)
    "final_call": "Accumulate",  # one of FINAL_CALL_OPTIONS in scoring.py
    "conviction": "Medium-High",
    "call_rationale": (
        "Structural tailwinds dominate: FY26 was India's highest-ever non-fossil capacity-addition "
        "year (55.3 GW), the Union Budget lifted MNRE's outlay ~30% YoY, and the sector's financing "
        "backbone is firing on all cylinders -- IREDA's loan book +22% YoY, REC's renewable book +30% "
        "YoY to ₹75,347 crore, and PFC's combined (with REC) loan assets past ₹11.5 lakh crore at a "
        "0.07% net NPA. A widened 23-company universe surfaces genuine quality dispersion within that "
        "growth: ACME Solar, Saatvik Green, Vikram Solar and Emmvee posted some of the strongest, "
        "best-margined prints in the whole grid, while Torrent Power's otherwise-solid FY26 masked a "
        "70%-YoY Q4 profit collapse, and JSW Energy's growth is increasingly debt-funded (net debt/"
        "EBITDA ex-CWIP 5.2x). Two additional overhangs earn this call 'Accumulate' rather than 'Go "
        "Long': (1) India's own Basic Customs Duty cut from 40% to 20% on modules (Budget 2025) "
        "partially erodes the import protection the manufacturing-scale-up thesis depends on, just as "
        "global polysilicon oversupply makes landed Chinese pricing more competitive; and (2) the "
        "rupee is trading near record lows (~₹95-96/USD), raising import costs for every capex-heavy "
        "IPP's under-construction pipeline. A live governance reminder: Gensol Engineering (SEBI fraud "
        "order, ~₹673 crore of IREDA/PFC loans now classified as fraud) is deliberately excluded from "
        "this universe -- underwriting discipline at the Enablers layer matters as much as headline "
        "capacity growth. Net: constructive on the structural growth story, selective on balance-sheet "
        "quality and governance within it."
    ),
    "key_drivers": [
        "Record FY26 non-fossil capacity addition of 55.3 GW (highest ever); India crossed 50% "
        "non-fossil installed capacity 5 years ahead of its 2030 NDC target.",
        "Union Budget 2026-27 raised MNRE's net allocation ~30% YoY to ₹32,915 crore; IREDA's own "
        "budgetary support rose 15.4% to ₹40,065 crore.",
        "The financing backbone is broad and deep, not just IREDA: REC's renewable loan book grew 30% "
        "YoY to ₹75,347 crore and PFC (combined with REC) crossed ₹11.5 lakh crore in loan assets at "
        "a 0.07% net NPA -- financing conditions are supportive across all three major public lenders.",
        "Domestic manufacturing scale-up: ALMM-listed module capacity reached ~144 GW/annum (+~99% "
        "YoY), with several names in this cohort (ACME Solar, Saatvik Green, Vikram Solar, Emmvee, "
        "Websol) posting >50% revenue growth and expanding margins in FY26, not just growing on thin "
        "profitability.",
    ],
    "key_risks": [
        "Grid evacuation/curtailment constraints are real and already showing up in numbers -- Adani "
        "Green flagged a ~₹1,300-1,500 crore FY26 EBITDA hit from curtailment and low merchant prices.",
        "Leverage is rising across capital-intensive IPPs/utilities as the sector scales capex (JSW "
        "Energy net debt/EBITDA ex-CWIP 5.2x; Adani Green's balance sheet remains a governance/leverage "
        "overhang that the market prices in via a de-rated multiple).",
        "India's own Basic Customs Duty cut from 40%/25% to 20%/20% on modules/cells (effective Feb "
        "2025) plus a rupee near record lows (~₹95-96/USD) is a two-sided cost/competitiveness "
        "squeeze: cheaper input polysilicon for domestic makers, but also cheaper landed Chinese "
        "finished-module competition and pricier imported BOS/inverters/BESS for capex-heavy IPPs.",
        "Competitive tariff compression in SECI auctions (tariffs discovered as low as ₹2.42-3.13/kWh) "
        "squeezes future project-level IRRs, and US anti-dumping/countervailing duties (~123%/~126%) "
        "on India-origin cells/modules threaten the economics of export-oriented manufacturers.",
        "Governance risk is not hypothetical: Gensol Engineering's SEBI fraud order and IREDA's "
        "subsequent ~₹673 crore fraud classification is a live reminder to underwrite lender "
        "discipline and promoter conduct, not just headline growth, across smaller EPC/developer names.",
    ],
    "what_would_change_the_call": [
        "A sustained, visible resolution of transmission/evacuation bottlenecks (large step-up in BESS "
        "deployment, faster ISTS commissioning) would support upgrading conviction toward 'Go Long'.",
        "A further leverage build-up or a credit-rating action at a large IPP (Adani Green, JSW Energy, "
        "or Torrent Power if the Q4 profit pressure persists) would be a key swing factor -- in either "
        "direction depending on which way it breaks.",
        "Escalation or removal of US trade actions on Indian solar exports would materially move "
        "manufacturer-tier scores (Waaree, Premier Energies, Websol, Emmvee) given their export "
        "exposure.",
        "A reversal of India's BCD cut (back toward 40%), or a sustained rupee recovery below ~₹92-93/"
        "USD, would meaningfully ease the cost/competitiveness squeeze flagged above.",
    ],
}

# ---------------------------------------------------------------------------
# Value chain layers
# ---------------------------------------------------------------------------
# avg_score is computed at runtime by scoring.aggregate() over each layer's
# constituent companies -- it is NOT hard-coded here, so it always reflects
# the COMPANIES list below (single source of truth).

VALUE_CHAIN_LAYERS = [
    {
        "id": "upstream",
        "name": "Upstream / Manufacturing",
        "description": (
            "Polysilicon, wafers/ingots, solar cells & modules, solar glass, and wind turbine "
            "generators (WTGs). The layer capturing the most structural re-rating in FY26 as ALMM, "
            "PLI, and import-substitution policy converge with genuine capacity scale-up."
        ),
    },
    {
        "id": "midstream",
        "name": "Midstream / EPC & Components",
        "description": (
            "Engineering-procurement-construction (EPC) contractors, hybrid IPP/CPP developers, and "
            "balance-of-system component makers that convert manufactured hardware into commissioned "
            "generation capacity."
        ),
    },
    {
        "id": "downstream",
        "name": "Downstream / IPPs & Utilities",
        "description": (
            "Independent power producers and diversified utilities that own and operate operating "
            "renewable generation assets, sell power under PPAs/merchant contracts, and carry the "
            "sector's balance-sheet and execution risk."
        ),
    },
    {
        "id": "enablers",
        "name": "Enablers / Policy & Financing",
        "description": (
            "The financing and tendering backbone -- IREDA's lending book and SECI's auction "
            "calendar -- plus the MNRE policy apparatus (ALMM, PLI, RPO, budget) that sets the rules "
            "of the game for every other layer."
        ),
    },
]

# ---------------------------------------------------------------------------
# Companies (12-20 target -> 15 here across all four layers)
# ---------------------------------------------------------------------------
# Score fields use the mandatory -3..+2 scale (see scoring.py).
# "overall_score" = blend_fundamental_sentiment(fundamentals_score, sentiment_score)
#                   pre-computed here for speed; app.py can recompute live.

COMPANIES = [
    # ----------------------------- UPSTREAM / MANUFACTURING -----------------
    {
        "id": "WAAREE",
        "name": "Waaree Energies",
        "ticker": "WAAREEENER.NS",
        "layer": "upstream",
        "market_cap_cr": 89000,
        "fundamentals_score": 1,
        "sentiment_score": 1,
        "overall_score": 1,
        "order_book_guidance": "Order book ~₹53,000 crore (up from ~₹47,000 crore a year prior); "
                                "FY27 operating EBITDA guided at ₹7,000-7,700 crore.",
        "analyst_consensus": "Mixed: Nomura Buy (target ₹3,750) vs Jefferies Underperform, post a "
                              "sharp Q4 margin miss -- house views diverge on FY27 margin trajectory.",
        "actionable_insight": "India's largest solar module maker (~26 GW capacity) with genuine "
                               "backward integration into ingots/wafers/glass/BESS. Watch working "
                               "capital: FY26 free cash flow was deeply negative despite doubled PAT.",
        "financial_snapshot": {
            "revenue_cr": 26537, "revenue_yoy": "+83.7%",
            "ebitda_cr": 6617, "ebitda_yoy": "+111.9%",
            "pat_cr": 3884, "pat_yoy": "+101.5%",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "Waaree Energies doubles EBITDA and PAT in FY26, guides FY27 EBITDA of "
                      "₹7,000-7,700 crore", "source": "SolarQuarter", "date": "2026-04-30",
             "score": 1, "url": "https://solarquarter.com/2026/04/30/waaree-energies-limited-doubles-ebitda-pat-in-fy26-achieves-highest-ever-production-and-accelerates-waaree-2-0-transition/"},
            {"title": "Q4 FY26 print shows record revenue growth but margin compression and a sharp "
                      "cash-conversion decline", "source": "ChartAlert", "date": "2026-05-01",
             "score": -1, "url": "https://chartalert.in/2026/05/01/waareeener-waaree-energies-q4-fy26-financial-results-29-apr-26/"},
        ],
        "ir_link": "https://www.waaree.com/investors",
        "data_confidence": "high",
        "score_rationale": "Strong structural position and doubled profits (+1 fundamentals) offset "
                            "by real margin/FCF concerns and a US anti-dumping/countervailing duty "
                            "overhang on export volumes (sentiment capped at +1, not +2).",
    },
    {
        "id": "PREMIER",
        "name": "Premier Energies",
        "ticker": "PREMIERENE.NS",
        "layer": "upstream",
        "market_cap_cr": 34000,
        "fundamentals_score": 1,
        "sentiment_score": 1,
        "overall_score": 1,
        "order_book_guidance": "Second-largest listed solar manufacturer by FY26 revenue among the "
                                "peer set; continues to scale cell/module capacity.",
        "analyst_consensus": "Broadly positive coverage as part of the 'Waaree, Premier, Emmvee lead "
                              "India's solar manufacturing surge' narrative from sell-side trackers.",
        "actionable_insight": "Clean #2 franchise in listed solar manufacturing with a much smaller "
                               "balance sheet than Waaree -- a relative-value way to play the same "
                               "ALMM/PLI theme with less single-name concentration risk.",
        "financial_snapshot": {
            "revenue_cr": 7824, "revenue_yoy": "n/a (peer-ranking disclosure only)",
            "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": 1510, "pat_yoy": "n/a (peer-ranking disclosure only)",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "FY26: Waaree, Premier Energies and Emmvee lead India's solar manufacturing "
                      "surge", "source": "Saur Energy", "date": "2026-06-01",
             "score": 1, "url": "https://www.saurenergy.com/solar-energy-news/fy26-waaree-premier-energies-and-emmvee-lead-indias-solar-manufacturing-surge-12019844"},
        ],
        "ir_link": "https://www.premierenergies.com/investors/",
        "data_confidence": "moderate",
        "score_rationale": "FY26 revenue/PAT figures are from a peer-ranking disclosure, not a full "
                            "standalone results breakdown -- fundamentals score held at +1 pending a "
                            "full quarterly filing review.",
    },
    {
        "id": "WEBSOL",
        "name": "Websol Energy System",
        "ticker": "WEBELSOLAR.NS",
        "layer": "upstream",
        "market_cap_cr": 4200,
        "fundamentals_score": 2,
        "sentiment_score": 2,
        "overall_score": 2,
        "order_book_guidance": "Closing order book of ₹1,161 crore; Cell Line-2 commissioned Sep 2025 "
                                "doubled cell capacity to ~1.2 GW, with a flagged TOPCon upgrade path "
                                "to ~1.35 GW integrated capacity.",
        "analyst_consensus": "Momentum/small-cap re-rating story -- best 30-day performer in a 28-name "
                              "green-energy index in April 2026 (+70.6%), backed by real earnings, not "
                              "just multiple expansion.",
        "actionable_insight": "Smallest-cap name in this grid but the highest-conviction earnings "
                               "beat of the set: triple-digit YoY growth in both revenue and PAT with "
                               "36%+ EBITDA margins. Liquidity/float risk is the main caveat at this "
                               "market cap.",
        "financial_snapshot": {
            "revenue_cr": 401, "revenue_yoy": "+132.1%",
            "ebitda_cr": None, "ebitda_yoy": "36.4% margin",
            "pat_cr": 125, "pat_yoy": "+157.9%",
            "period": "Q4 FY26 (quarter ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "Websol Energy Systems +70.6% in 30 days on Q4 FY26 earnings beat and doubled "
                      "cell capacity", "source": "Saur Energy", "date": "2026-05-01",
             "score": 2, "url": "https://www.saurenergy.com/solar-energy-news/the-era-of-the-green-company-why-traditional-markets-are-old-news-11785910"},
        ],
        "ir_link": "https://www.websolenergy.com/investors",
        "data_confidence": "high",
        "score_rationale": "Genuine earnings-backed re-rating (not just a momentum move): triple-"
                            "digit revenue/PAT growth, expanding order book, and a credible capacity "
                            "roadmap (TOPCon upgrade ahead of the ALMM List-III 2028 deadline).",
    },
    {
        "id": "BOROSIL",
        "name": "Borosil Renewables",
        "ticker": "BORORENEW.NS",
        "layer": "upstream",
        "market_cap_cr": 8600,
        "fundamentals_score": 1,
        "sentiment_score": 1,
        "overall_score": 1,
        "order_book_guidance": "India's principal listed solar-glass name -- positioned squarely on "
                                "the import-substitution trade as domestic module manufacturing scales.",
        "analyst_consensus": "Included among the top-quartile 30-day gainers (+33.0%) in the April "
                              "2026 green-energy index rally alongside Suzlon and Inox Wind.",
        "actionable_insight": "A leveraged, indirect way to play India's module manufacturing build-"
                               "out: every GW of new domestic cell/module capacity needs solar glass, "
                               "and China+1 sourcing preference favors the domestic incumbent.",
        "financial_snapshot": {
            "revenue_cr": None, "revenue_yoy": None,
            "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": None, "pat_yoy": None,
            "period": "Full FY26 standalone print not independently verified in this research pass",
        },
        "recent_news": [
            {"title": "Green Energy Index outshines Nifty in April 2026; Borosil Renewables among "
                      "top-quartile gainers on the import-substitution trade", "source": "Saur Energy",
             "date": "2026-05-01", "score": 1,
             "url": "https://www.saurenergy.com/solar-energy-news/the-era-of-the-green-company-why-traditional-markets-are-old-news-11785910"},
        ],
        "ir_link": "https://borosilrenewables.com/investors",
        "data_confidence": "moderate",
        "score_rationale": "Strategic positioning is clearly favorable, but this pass could not "
                            "independently verify a full FY26 P&L -- refresh before citing hard "
                            "numbers to a client.",
    },
    {
        "id": "SUZLON",
        "name": "Suzlon Energy",
        "ticker": "SUZLON.NS",
        "layer": "upstream",
        "market_cap_cr": 73000,
        "fundamentals_score": 1,
        "sentiment_score": 0,
        "overall_score": 1,
        "order_book_guidance": "Order book ~5.9 GW (66% from PSU + C&I segments); S144 turbine "
                                "platform has ~9 GW of cumulative order intake. Net cash position of "
                                "₹2,384 crore as of 31 Mar 2026.",
        "analyst_consensus": "Fundamentally strong (revenue +54%, PAT +53% for FY26) but the stock "
                              "still fell ~17% over the trailing year into the print -- the market is "
                              "pricing in concern about order-inflow deceleration ahead.",
        "actionable_insight": "India's clearest domestic wind-turbine franchise, with management "
                               "guiding 8-9 GW of FY27 sector installations. Execution (turnaround "
                               "from a leveraged past) is now proven; the debate has shifted to order "
                               "momentum, not solvency.",
        "financial_snapshot": {
            "revenue_cr": 16679, "revenue_yoy": "+53.7%",
            "ebitda_cr": 3022, "ebitda_yoy": "+63%",
            "pat_cr": 3163, "pat_yoy": "+53%",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "Suzlon FY26 net profit jumps 53% to ₹3,163 crore on record India deliveries",
             "source": "Business Standard / aggregator", "date": "2026-05-25", "score": 1,
             "url": "https://scanx.trade/stock-market-news/companies/suzlon-energy-q4-results-revenue-surges-to-54-7b-rupees-net-profit-beats-estimates/41248548"},
            {"title": "Q4 order inflow appears muted; concerns flagged about the pace of a shift to "
                      "EPC contracts", "source": "Yahoo Finance / GuruFocus earnings-call highlights",
             "date": "2026-05-25", "score": -1,
             "url": "https://finance.yahoo.com/sectors/energy/articles/suzlon-energy-ltd-bom-532667-190048465.html"},
        ],
        "ir_link": "https://www.suzlon.com/investors",
        "data_confidence": "high",
        "score_rationale": "Fundamentals are unambiguously strong (+1); sentiment held at 0 given "
                            "one-year share-price underperformance despite the beat, reflecting "
                            "market skepticism on order-inflow momentum into FY27.",
    },
    {
        "id": "INOXWIND",
        "name": "Inox Wind",
        "ticker": "INOXWIND.NS",
        "layer": "upstream",
        "market_cap_cr": 15460,
        "fundamentals_score": 1,
        "sentiment_score": 1,
        "overall_score": 1,
        "order_book_guidance": "Net order book ~3.1-3.2 GW (18-24 months revenue visibility); FY26 "
                                "EBITDA margin guidance upgraded to 20-22%. Group entity Inox Clean "
                                "plans 3 GW/year of hybrid IPP builds, feeding a captive order pipeline.",
        "analyst_consensus": "+33.7% 30-day mover in the April 2026 green-energy index rally, "
                              "underpinned by India's highest-ever single-year wind addition (6.1 GW "
                              "national) rather than pure sentiment.",
        "actionable_insight": "Turnaround story with real margin expansion (EBITDA margin swung from "
                               "-32% to +26% over three years) and an O&M arm (Inox Green, ~13.3 GWp "
                               "portfolio) that is becoming a second profit engine via a pending "
                               "demerger/relisting of Inox Renewable Solutions.",
        "financial_snapshot": {
            "revenue_cr": 4569, "revenue_yoy": "n/a (3-yr total-income comparison disclosed)",
            "ebitda_cr": 1232, "ebitda_yoy": "26% margin vs -32% in FY23",
            "pat_cr": None, "pat_yoy": None,
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "Inox Wind: 3.1 GW order book and a 4.X MW turbine platform underpin the next "
                      "growth phase", "source": "Trade Brains", "date": "2026-06-25", "score": 1,
             "url": "https://tradebrains.in/inox-wind-can-its-3-1-gw-order-book-and-4-x-mw-platform-unlock-more-growth/"},
        ],
        "ir_link": "https://www.inoxwind.com/investor-relation",
        "data_confidence": "high",
        "score_rationale": "Real, earnings-backed turnaround (fundamentals +1) with strong sector "
                            "tailwinds (highest-ever national wind addition); scored +1 rather than "
                            "+2 given lower revenue-visibility precision versus Suzlon.",
    },
    {
        "id": "VIKRAMSOLAR",
        "name": "Vikram Solar",
        "ticker": "VIKRAMSOLAR.NS",
        "layer": "upstream",
        "market_cap_cr": None,
        "fundamentals_score": 1,
        "sentiment_score": 1,
        "overall_score": 1,
        "order_book_guidance": "Order book of 8.2 GW as of 31 Mar 2026 following record Q4 bookings "
                                "of 1.9 GW; approved ₹3,726 crore capex; completed transition to a "
                                "fully G12R-based module portfolio; new CEO (Sameer Nagpal) appointed "
                                "to lead the next expansion phase.",
        "analyst_consensus": "Strongest-ever FY26 print with visibly improving unit economics "
                              "(EBITDA margin 14%→19%) and a meaningfully de-risked customer base.",
        "actionable_insight": "The standout de-risking story in this manufacturing cohort: top-5 "
                               "customer revenue concentration fell from 80% (FY25) to 47% (FY26) "
                               "even as the order book more than doubled -- a genuine diversification "
                               "of the demand base, not just growth on a narrow customer set.",
        "financial_snapshot": {
            "revenue_cr": 4802, "revenue_yoy": "+40%",
            "ebitda_cr": 917, "ebitda_yoy": "+86% (margin 19% vs 14% in FY25)",
            "pat_cr": 470, "pat_yoy": "+236%",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "Vikram Solar posts record FY26 revenue, approves ₹3,726 crore capex",
             "source": "Power Peak Digest", "date": "2026-05-08", "score": 1,
             "url": "https://powerpeakdigest.com/vikram-solar-posts-fy26-revenue-approves-rs3726crore-capex/"},
        ],
        "ir_link": "https://www.vikramsolar.com/investors/",
        "data_confidence": "high",
        "score_rationale": "Sharp margin expansion, record order book, and a materially de-risked "
                            "customer base earn +1 fundamentals; sentiment held at +1 (not +2) "
                            "pending more history on execution against the newly-approved capex plan.",
    },
    {
        "id": "EMMVEE",
        "name": "Emmvee Photovoltaic Power",
        "ticker": None,  # listing/ticker not independently confirmed this pass -- verify before use
        "layer": "upstream",
        "market_cap_cr": None,
        "fundamentals_score": 2,
        "sentiment_score": 1,
        "overall_score": 1,
        "order_book_guidance": "9.4 GW order book as of FY26-end; cell manufacturing flagged by "
                                "management as a major contributor to margin improvement.",
        "analyst_consensus": "One of the sector's biggest FY26 gainers by growth rate -- Chairman "
                              "Manjunatha D.V. attributes performance to the integrated manufacturing "
                              "model and disciplined execution.",
        "actionable_insight": "Bengaluru-based and the fastest-growing name in this manufacturing "
                               "cohort by percentage terms (revenue +116%, PAT +193%); management's "
                               "own framing -- that future competitiveness depends on integration and "
                               "supply-chain control rather than scale alone -- is worth watching "
                               "against Waaree's and Premier's own backward-integration moves.",
        "financial_snapshot": {
            "revenue_cr": 5050, "revenue_yoy": "+116%",
            "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": 1082, "pat_yoy": "+193%",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "FY26: Waaree, Premier Energies and Emmvee lead India's solar manufacturing "
                      "surge", "source": "Saur Energy", "date": "2026-06-10", "score": 2,
             "url": "https://www.saurenergy.com/solar-energy-news/fy26-waaree-premier-energies-and-emmvee-lead-indias-solar-manufacturing-surge-12019844"},
        ],
        "ir_link": None,
        "data_confidence": "moderate",
        "score_rationale": "Exceptional growth (+2 fundamentals) is real and disclosed via company "
                            "filings, but this pass could not independently confirm listing status/"
                            "ticker or pull a full balance sheet -- sentiment and confidence held "
                            "back a notch pending that verification.",
    },
    {
        "id": "SAATVIK",
        "name": "Saatvik Green Energy",
        "ticker": "SAATVIK.NS",
        "layer": "upstream",
        "market_cap_cr": None,
        "fundamentals_score": 2,
        "sentiment_score": 1,
        "overall_score": 1,
        "order_book_guidance": "Order book ~5.89 GW as of 31 Mar 2026; Ambala facility at full 4.8 GW "
                                "module capacity; Odisha Phase-2 solar cell capacity revised upward "
                                "from 2.4 GW to 3.6 GW; announced entry into ingot/wafer manufacturing "
                                "(6 GW proposed) and a 2 GW in-house encapsulant (EPE) plant.",
        "analyst_consensus": "Newly listed in FY26 (IPO'd on Indian exchanges during the year) with "
                              "its strongest-ever revenue, EBITDA and PAT in its debut year as a "
                              "public company.",
        "actionable_insight": "The most aggressively backward-integrating name in this cohort -- "
                               "module, cell, encapsulant, and now ingot/wafer -- alongside a debt-"
                               "equity ratio that improved sharply from 1.34x to 0.65x in FY26, "
                               "a genuinely de-risked balance sheet for a company scaling this fast.",
        "financial_snapshot": {
            "revenue_cr": 4548, "revenue_yoy": "+111%",
            "ebitda_cr": 581, "ebitda_yoy": "+62%",
            "pat_cr": 357, "pat_yoy": "+64%",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "Saatvik Green Energy posts record FY26 revenue and profitability, debt-equity "
                      "improves from 1.34x to 0.65x", "source": "pv magazine India",
             "date": "2026-05-21", "score": 1,
             "url": "https://www.pv-magazine-india.com/2026/05/21/saatvik-green-energy-ltd-crosses-inr-45-48-billion-in-fy26-revenue/"},
        ],
        "ir_link": "https://saatvikgroup.com/",
        "data_confidence": "high",
        "score_rationale": "Strong, disclosed growth plus a materially de-levered balance sheet in "
                            "its IPO year earns +2 fundamentals; sentiment held at +1 given the very "
                            "short public trading history to judge market conviction against.",
    },
    {
        "id": "OSWALPUMPS",
        "name": "Oswal Pumps",
        "ticker": "OSWALPUMPS.NS",
        "layer": "upstream",
        "market_cap_cr": None,
        "fundamentals_score": 1,
        "sentiment_score": 0,
        "overall_score": 1,
        "order_book_guidance": "Active order book of 19,912 pumps (PM-KUSUM direct/indirect, Magel "
                                "Tyala, exports) plus a near-term pipeline exceeding 25,000 pumps; "
                                "beginning diversification into rooftop/utility/C&I solar EPC with a "
                                "300 MW pipeline; tracking PM-KUSUM 2.0 rollout for FY27 scaling.",
        "analyst_consensus": "Record FY26 income and profit, but flagged margin compression and a "
                              "sharp rise in receivables / negative operating cash flow alongside "
                              "the rapid expansion -- a growth-vs-cash-discipline tension worth "
                              "watching into FY27.",
        "actionable_insight": "A different way to play India's solar-irrigation policy push (PM-"
                               "KUSUM) than the utility-scale names -- niche, high-growth, but with "
                               "real working-capital strain: EBITDA margin compressed ~450bps (29.4% "
                               "→24.9%) as competitively-priced direct-scheme supply grew as a share "
                               "of the mix.",
        "financial_snapshot": {
            "revenue_cr": 2064, "revenue_yoy": "+44.3%",
            "ebitda_cr": None, "ebitda_yoy": "24.9% margin, down ~450bps YoY",
            "pat_cr": 376, "pat_yoy": "+34%",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "Oswal Pumps posts strong FY26 growth amid sharp rise in receivables",
             "source": "Saur Energy", "date": "2026-05-18", "score": 0,
             "url": "https://www.saurenergy.com/solar-energy-news/oswal-pumps-posts-strong-fy26-growth-amid-sharp-rise-in-receivables-11845967"},
        ],
        "ir_link": None,
        "data_confidence": "high",
        "score_rationale": "Strong headline growth (+1 fundamentals) offset by genuine margin "
                            "compression and a cash-conversion warning sign (sentiment held at 0) -- "
                            "the same working-capital pattern flagged at Waaree, on a smaller, "
                            "policy-scheme-dependent revenue base.",
    },
    # ------------------------------ MIDSTREAM / EPC --------------------------
    {
        "id": "KPIGREEN",
        "name": "KPI Green Energy",
        "ticker": "KPIGREEN.NS",
        "layer": "midstream",
        "market_cap_cr": 8700,
        "fundamentals_score": 1,
        "sentiment_score": 0,
        "overall_score": 1,
        "order_book_guidance": "Cumulative installed + upcoming portfolio of 4.74 GW (2.17 GW IPP, "
                                "2.57 GW CPP); new frameworks with Senvion India (up to 2 GW wind/"
                                "hybrid) and Inox Solar (2.5 GW solar/hybrid).",
        "analyst_consensus": "Fast-growing regional (Gujarat-centric) hybrid IPP/CPP developer; "
                              "richly valued (~₹8,700 crore market cap on a still-mid-size revenue "
                              "base) which caps sentiment despite strong growth.",
        "actionable_insight": "A distinctive hybrid IPP+CPP (captive power producer) model gives "
                               "revenue diversification other pure IPPs lack, but geographic "
                               "concentration in Gujarat is a real regulatory-single-point risk.",
        "financial_snapshot": {
            "revenue_cr": 1931, "revenue_yoy": "+64% (9M FY26)",
            "ebitda_cr": 701, "ebitda_yoy": "+71% (9M FY26)",
            "pat_cr": 354, "pat_yoy": "+60% (9M FY26)",
            "period": "9M FY26 (Apr-Dec 2025)",
        },
        "recent_news": [
            {"title": "KPI Green Energy revenue jumps 64% in 9M FY26 as renewable portfolio expands "
                      "to 4.74 GW", "source": "Energy Watch", "date": "2026-01-22", "score": 1,
             "url": "https://www.energywatch.in/companies/kpi-green-energy-revenue-jumps-64-in-9m-fy26-as-renewable-portfolio-expands-to-474-gw"},
        ],
        "ir_link": "https://www.kpigreenenergy.com/investors",
        "data_confidence": "high",
        "score_rationale": "Strong growth (+1 fundamentals) tempered by valuation and single-state "
                            "concentration risk (sentiment held at 0).",
    },
    {
        "id": "SWSOLAR",
        "name": "Sterling and Wilson Renewable Energy",
        "ticker": "SWSOLAR.NS",
        "layer": "midstream",
        "market_cap_cr": None,
        "fundamentals_score": 0,
        "sentiment_score": 1,
        "overall_score": 0,
        "order_book_guidance": "Pure-play solar EPC major; specific FY26 order-book figures were not "
                                "independently verified in this research pass -- refresh before use.",
        "analyst_consensus": "Included among top-quartile 30-day gainers (+39.9%) in the April 2026 "
                              "green-energy index rally, consistent with broad EPC-segment strength.",
        "actionable_insight": "A key EPC bellwether for utility-scale solar execution capacity in "
                               "India; verify the latest quarterly print (order inflow, working "
                               "capital days) before forming a fundamentals view -- this app's seed "
                               "data intentionally flags this name as needing a refresh.",
        "financial_snapshot": {
            "revenue_cr": None, "revenue_yoy": None, "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": None, "pat_yoy": None,
            "period": "NOT VERIFIED in this research pass -- refresh before client use",
        },
        "recent_news": [
            {"title": "Green Energy Index outshines Nifty in April 2026 -- EPC names among top "
                      "performers", "source": "Saur Energy", "date": "2026-05-01", "score": 1,
             "url": "https://www.saurenergy.com/solar-energy-news/the-era-of-the-green-company-why-traditional-markets-are-old-news-11785910"},
        ],
        "ir_link": "https://www.sterlingandwilsonre.com/investors",
        "data_confidence": "low",
        "score_rationale": "DATA GAP flagged deliberately: fundamentals score held at Neutral (0) "
                            "pending verification of a real FY26 quarterly filing. Do not treat this "
                            "as a considered fundamentals call.",
    },
    # --------------------------- DOWNSTREAM / IPPs & UTILITIES ---------------
    {
        "id": "ADANIGREEN",
        "name": "Adani Green Energy",
        "ticker": "ADANIGREEN.NS",
        "layer": "downstream",
        "market_cap_cr": 186000,
        "fundamentals_score": 1,
        "sentiment_score": -1,
        "overall_score": 0,
        "order_book_guidance": "28 GW of signed PPAs; targeting 50 GW operational capacity by 2030 "
                                "(19.3 GW operational as of FY26-end, +35% YoY). Battery storage "
                                "scaling from 1.4 GWh toward a >10 GWh FY27 target.",
        "analyst_consensus": "Operationally best-in-class execution (highest greenfield capacity "
                              "addition globally outside China in FY26) but the stock has corrected "
                              "sharply from a 52-week high of ~₹2,200 to ~₹1,178 on leverage and "
                              "governance concerns that predate this fiscal year.",
        "actionable_insight": "India's largest pure-play RE IPP by operating capacity, with best-in-"
                               "class 91% EBITDA margins on the power-supply business -- but the "
                               "FY26 EBITDA hit of ₹1,300-1,500 crore from curtailment/merchant "
                               "pricing is a live reminder that evacuation infrastructure, not "
                               "generation capacity, is now the binding constraint.",
        "financial_snapshot": {
            "revenue_cr": 11602, "revenue_yoy": "+22%",
            "ebitda_cr": 10865, "ebitda_yoy": "+23%",
            "pat_cr": None, "pat_yoy": "Q4 PAT ₹397-514cr range across reported cuts, +73% YoY (Q4)",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "Adani Green delivers highest-ever greenfield capacity addition of 5.1 GW in "
                      "FY26, core EBITDA up 23%", "source": "Adani Green Energy (company release)",
             "date": "2026-04-24", "score": 1,
             "url": "https://www.adanigreenenergy.com/newsroom/media-releases/adani-green-energy-delivers-highest-ever-greenfield-annual-capacity"},
            {"title": "Curtailment and low merchant prices cost an estimated ₹1,300-1,500 crore of "
                      "FY26 EBITDA; stock has corrected sharply on leverage/governance concerns",
             "source": "Yahoo Finance (Q4 earnings-call highlights)", "date": "2026-04-27",
             "score": -1,
             "url": "https://finance.yahoo.com/sectors/energy/articles/adani-green-energy-ltd-bom-070229595.html"},
        ],
        "ir_link": "https://www.adanigreenenergy.com/investors",
        "data_confidence": "high",
        "score_rationale": "Operational execution is genuinely excellent (+1 fundamentals) but "
                            "sentiment is held at -1 given the balance-sheet/governance overhang "
                            "the market continues to price via a de-rated multiple -- netting to a "
                            "Neutral (0) overall score rather than a straightforward bullish call.",
    },
    {
        "id": "TATAPOWER",
        "name": "Tata Power",
        "ticker": "TATAPOWER.NS",
        "layer": "downstream",
        "market_cap_cr": 128000,
        "fundamentals_score": 1,
        "sentiment_score": 1,
        "overall_score": 1,
        "order_book_guidance": "Renewable portfolio 11.6 GW (5.1 GW under construction); crossed 10 "
                                "GW of cumulative solar EPC execution; 10 GW clean capacity under "
                                "construction including a 5 GW hybrid/FDRE pipeline.",
        "analyst_consensus": "Diversified, PSU-adjacent credibility (AA domestic rating, S&P BBB/"
                              "Stable) -- viewed as the 'steady compounder' relative to higher-beta "
                              "pure-play IPPs.",
        "actionable_insight": "The most diversified name in this grid (generation + T&D + rooftop "
                               "solar + EV charging + solar manufacturing), with 47% of capacity now "
                               "clean/green. Rooftop solar (Tata Power Solaroof) is the standout "
                               "growth engine, riding PM Surya Ghar tailwinds.",
        "financial_snapshot": {
            "revenue_cr": 63681, "revenue_yoy": "consolidated, +group-wide",
            "ebitda_cr": 16090, "ebitda_yoy": "+11%",
            "pat_cr": 5118, "pat_yoy": "+7%",
            "period": "FY26 (year ended 31 Mar 2026, consolidated across all businesses)",
        },
        "recent_news": [
            {"title": "Tata Power FY26 Integrated Annual Report: 16.7 GW capacity, 47% clean/green, "
                      "PAT up 7% YoY", "source": "Tata Power (BRSR/annual filing)",
             "date": "2026-06-10", "score": 1,
             "url": "https://scanx.trade/stock-market-news/companies/tata-power-files-brsr-for-fy26-with-16-7-gw-capacity/42662209"},
        ],
        "ir_link": "https://www.tatapower.com/investor-hub",
        "data_confidence": "high",
        "score_rationale": "Steady, diversified growth with a strong credit profile earns a clean "
                            "+1 on both fundamentals and sentiment -- lower beta than pure-play RE "
                            "IPPs, which is itself part of the investment case.",
    },
    {
        "id": "NTPCGREEN",
        "name": "NTPC Green Energy",
        "ticker": "NTPCGREEN.NS",
        "layer": "downstream",
        "market_cap_cr": 82000,
        "fundamentals_score": 1,
        "sentiment_score": 0,
        "overall_score": 1,
        "order_book_guidance": "Added 6 GW in FY26 (beat its own 5 GW target); guiding 8 GW additions "
                                "in each of FY27 and FY28, en route to parent NTPC's 60 GW renewable-"
                                "by-2032 target within a 149 GW total-capacity group goal.",
        "analyst_consensus": "PSU-backed execution risk is low, but higher financing costs and "
                              "depreciation from rapid capex have weighed on quarterly profits, "
                              "keeping the stock range-bound (~₹93-110) through FY26.",
        "actionable_insight": "The cleanest 'policy-aligned, low-execution-risk' way to play India's "
                               "500 GW non-fossil target -- but near-term profitability is capex-"
                               "depreciation-suppressed, so this is a multi-year capacity-growth "
                               "story more than a near-term earnings one.",
        "financial_snapshot": {
            "revenue_cr": None, "revenue_yoy": None, "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": None, "pat_yoy": None,
            "period": "Capacity metrics verified; full P&L not independently re-verified this pass",
        },
        "recent_news": [
            {"title": "NTPC Green exceeds FY26 capacity-addition target, adds 6 GW against a 5 GW "
                      "plan", "source": "Multibagg market news", "date": "2026-04-02", "score": 1,
             "url": "https://www.multibagg.ai/market-pulse/articles/ntpc-green-fy26-capacity-addition-cmnhma27f000aql0jf4g6kagx"},
        ],
        "ir_link": "https://www.ntpcgreenenergy.com/investors",
        "data_confidence": "moderate",
        "score_rationale": "Execution (capacity delivery) is unambiguously strong (+1 fundamentals); "
                            "sentiment held at 0 given a range-bound stock reflecting near-term "
                            "profitability pressure from financing costs and depreciation.",
    },
    {
        "id": "JSWENERGY",
        "name": "JSW Energy",
        "ticker": "JSWENERGY.NS",
        "layer": "downstream",
        "market_cap_cr": 95000,
        "fundamentals_score": 0,
        "sentiment_score": 0,
        "overall_score": 0,
        "order_book_guidance": "Total locked-in generation capacity of ~29.9 GW (12.8 GW operational, "
                                "~12.5 GW under construction, ~4.6 GW pipeline); renewables now ~56% "
                                "of the operating portfolio.",
        "analyst_consensus": "Strong headline growth (Q4 revenue +39%, EBITDA +72%) is real, but net "
                              "debt-to-EBITDA (ex-CWIP) of 5.2x and net debt/equity of 2.1x are "
                              "levered enough that most desks pair the growth story with a leverage "
                              "caveat.",
        "actionable_insight": "A genuinely diversified energy platform now spanning renewables, "
                               "thermal, hydro, battery manufacturing (5 GWh Pune plant), and green "
                               "hydrogen (India's largest commercial plant, 3,800 tpa) -- but the "
                               "growth is debt-funded at a pace that warrants monitoring, not "
                               "avoidance.",
        "financial_snapshot": {
            "revenue_cr": 4851, "revenue_yoy": "+39% (Q4 FY26)",
            "ebitda_cr": 2602, "ebitda_yoy": "+72% (Q4 FY26)",
            "pat_cr": 574, "pat_yoy": "+38% (Q4 FY26, consolidated)",
            "period": "Q4 FY26 (quarter ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "JSW Energy Q4 FY26 revenue +39%, EBITDA +72%, but net debt rises to ~₹65,834 "
                      "crore on capex/M&A funding", "source": "Saur Energy", "date": "2026-05-12",
             "score": 0,
             "url": "https://www.saurenergy.com/solar-energy-news/jsw-energy-reports-39-revenue-growth-in-q4-fy26-on-renewable-energy-expansion-11825311"},
        ],
        "ir_link": "https://www.jswenergy.in/investors",
        "data_confidence": "high",
        "score_rationale": "Genuinely strong growth is offset one-for-one by a genuine leverage "
                            "build-up (net debt/EBITDA ex-CWIP 5.2x) -- scored Neutral (0) on both "
                            "legs to reflect that tension honestly rather than picking a side.",
    },
    {
        "id": "RENEW",
        "name": "ReNew Energy Global",
        "ticker": "RNW",  # Nasdaq-listed ADR; not an NSE/BSE ticker
        "layer": "downstream",
        "market_cap_cr": None,
        "fundamentals_score": 0,
        "sentiment_score": 0,
        "overall_score": 0,
        "order_book_guidance": "One of India's largest independent RE power producers by operating "
                                "portfolio; specific FY26 quarterly figures were not independently "
                                "re-verified in this research pass -- refresh before use.",
        "analyst_consensus": "NOT VERIFIED in this research pass.",
        "actionable_insight": "Included in the value-chain map for completeness given its scale in "
                               "the downstream IPP layer, but this app deliberately does NOT assert "
                               "a fundamentals view here -- pull ReNew's latest 20-F/quarterly filing "
                               "before forming or presenting an opinion to a client.",
        "financial_snapshot": {
            "revenue_cr": None, "revenue_yoy": None, "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": None, "pat_yoy": None,
            "period": "NOT VERIFIED in this research pass -- refresh before client use",
        },
        "recent_news": [],
        "ir_link": "https://www.renew.com/investor-relations/",
        "data_confidence": "low",
        "score_rationale": "DATA GAP flagged deliberately: held at Neutral (0) on both legs pending "
                            "verification. Included in the value chain map for completeness, not as "
                            "a considered call.",
    },
    {
        "id": "TORRENT",
        "name": "Torrent Power",
        "ticker": "TORNTPOWER.NS",
        "layer": "downstream",
        "market_cap_cr": None,
        "fundamentals_score": 0,
        "sentiment_score": 0,
        "overall_score": 0,
        "order_book_guidance": "Renewable capacity 2,002 MW of a 5,094 MW total generation portfolio "
                                "(82% clean/green including gas); ~4.0 GW renewable under construction "
                                "plus 3 GW pumped storage; targeting 10 GW renewable by 2030; ₹27,830 "
                                "crore planned renewable capex.",
        "analyst_consensus": "FY26 full-year results were solid (revenue ₹28,966cr, PAT ₹2,469cr, "
                              "one of the best balance sheets in private power with net debt/EBITDA "
                              "2.06x), but Q4 FY26 standalone PAT fell 70% YoY to ₹318cr on higher "
                              "depreciation/finance costs and regulatory true-ups -- a real quarterly "
                              "wobble inside an otherwise strong year.",
        "actionable_insight": "A diversified gas+renewable+distribution utility rather than a pure "
                               "RE play today (renewables are ~39% of current capacity) -- the "
                               "investment case rests on the ~10.6 GW capacity roadmap and best-in-"
                               "class balance sheet more than on today's renewable mix. The Q4 profit "
                               "decline is worth understanding before treating the FY26 headline "
                               "number as the run-rate.",
        "financial_snapshot": {
            "revenue_cr": 28966, "revenue_yoy": "FY26 full year",
            "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": 2469, "pat_yoy": "FY26 full year (Q4 alone: -70% YoY to ₹318cr)",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "Torrent Power reports FY26 results, targets 10 GW RE capacity by 2030",
             "source": "SolarQuarter", "date": "2026-05-13", "score": 1,
             "url": "https://solarquarter.com/2026/05/13/torrent-power-limited-reports-fy26-results-announces-expansion-across-renewable-thermal-and-storage-energy-segments/"},
            {"title": "Torrent Power Q4 FY26: standalone PAT down 70% to ₹318 crore",
             "source": "Univest", "date": "2026-05-13", "score": -1,
             "url": "https://univest.in/blogs/torrent-power-q4-fy26-results-pat-rs-318-crore-down-70-percent"},
        ],
        "ir_link": "https://www.torrentpower.com/investor.php",
        "data_confidence": "high",
        "score_rationale": "Strong balance sheet and full-year numbers (+1-worthy) are directly "
                            "offset by a real, unexplained-by-one-line-item Q4 profit collapse "
                            "(-1-worthy) -- netted to Neutral (0) rather than picking a side before "
                            "management clarifies the driver on the next call.",
    },
    {
        "id": "ACMESOLAR",
        "name": "ACME Solar Holdings",
        "ticker": "ACMESOLAR.NS",
        "layer": "downstream",
        "market_cap_cr": None,
        "fundamentals_score": 2,
        "sentiment_score": 1,
        "overall_score": 2,
        "order_book_guidance": "2,990 MW operational; 5,081 MW under-construction portfolio; 3,280 MW "
                                "cumulative PPA signed capacity in FY26; ~2.3 GWh of BESS commissioned "
                                "(one of India's largest); >₹15,000 crore of debt tied up for 1.5 GW "
                                "of new capacity; targeting 1.5 GW generation + 10 GWh battery "
                                "commissioning in FY27.",
        "analyst_consensus": "One of the strongest prints in this entire dashboard: revenue +59% YoY, "
                              "EBITDA +61% YoY at a >90% margin, PAT nearly doubled (+99%), cash ROE "
                              "of 20.1% -- management flagged curtailment/grid-connectivity delays as "
                              "the main operational friction, with ~80% of projects now aligned to "
                              "Central Transmission Utility infrastructure to reduce that risk.",
        "actionable_insight": "The purest, highest-quality small-to-mid-cap RE IPP growth story in "
                               "this grid by the numbers -- the >90% EBITDA margin and aggressive, "
                               "early BESS-first strategy (monetizing storage on a merchant/tariff-"
                               "arbitrage basis) stand out versus peers still mostly PPA-only.",
        "financial_snapshot": {
            "revenue_cr": 2507, "revenue_yoy": "+59.2%",
            "ebitda_cr": 2265, "ebitda_yoy": "+61.2% (90.3% margin)",
            "pat_cr": 498, "pat_yoy": "+98.5%",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "ACME Solar Holdings nearly doubles FY26 profit as revenue surges 59% on "
                      "renewable capacity expansion", "source": "SolarQuarter", "date": "2026-05-08",
             "score": 2,
             "url": "https://solarquarter.com/2026/05/08/acme-solar-holdings-limited-nearly-doubles-fy26-profit-as-revenue-surges-59-on-renewable-capacity-expansion/"},
        ],
        "ir_link": "https://www.acmesolar.in/",
        "data_confidence": "high",
        "score_rationale": "Best-in-class margins, near-doubled profit, and an early, credible BESS "
                            "strategy earn +2 fundamentals; sentiment held at +1 given real (if "
                            "currently low-financial-impact) curtailment and CTU grid-connectivity "
                            "delays flagged by management itself.",
    },
    # --------------------------- ENABLERS / POLICY & FINANCING ---------------
    {
        "id": "IREDA",
        "name": "IREDA (Indian Renewable Energy Development Agency)",
        "ticker": "IREDA.NS",
        "layer": "enablers",
        "market_cap_cr": 45000,
        "fundamentals_score": 2,
        "sentiment_score": 1,
        "overall_score": 2,
        "order_book_guidance": "FY26 loan book ₹93,075 crore (+22% YoY); FY26 sanctions ₹51,883 "
                                "crore (+9%); disbursements ₹34,946 crore (+16%). Board approved "
                                "enhanced borrowing plans of ₹75,800 crore for FY26-27.",
        "analyst_consensus": "Received an inaugural international credit rating (CareEdge Global "
                              "BBB+/Stable) for its IFSC subsidiary, matching India's sovereign "
                              "rating -- a positive institutional-credibility signal.",
        "actionable_insight": "The sector's dominant public financing conduit -- IREDA's loan-book "
                               "growth is arguably a cleaner real-time proxy for underlying RE capex "
                               "momentum than any single developer's numbers. Asset quality through "
                               "a rate cycle is the main watch-item for a lender growing this fast.",
        "financial_snapshot": {
            "revenue_cr": None, "revenue_yoy": None,
            "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": None, "pat_yoy": None,
            "period": "FY26 (year ended 31 Mar 2026) -- loan-book metrics only; provisional, "
                      "subject to audit per company disclosure",
        },
        "recent_news": [
            {"title": "IREDA achieves highest-ever annual loan sanctions and disbursements in FY26",
             "source": "PSU Watch / Business Standard (PTI wire)", "date": "2026-04-01", "score": 2,
             "url": "https://www.business-standard.com/companies/news/ireda-achieves-highest-ever-loan-sanctions-disbursements-in-fy26-126040100293_1.html"},
        ],
        "ir_link": "https://www.ireda.in/investors-section",
        "data_confidence": "high",
        "score_rationale": "Record, broad-based growth across every disclosed lending metric plus a "
                            "new international rating milestone earns the top score in this grid "
                            "(+2) -- this is the financing engine underwriting the rest of the sector.",
    },
    {
        "id": "PFC",
        "name": "Power Finance Corporation (PFC)",
        "ticker": "PFC.NS",
        "layer": "enablers",
        "market_cap_cr": None,
        "fundamentals_score": 2,
        "sentiment_score": 1,
        "overall_score": 2,
        "order_book_guidance": "India's largest NBFC loan book at ₹11.53-11.64 lakh crore "
                                "(consolidated with REC), of which ~₹1.65 lakh crore is a renewable "
                                "energy portfolio; has supported ~66 GW of RE capacity (~24% of "
                                "India's non-fossil installed base); gross NPA just 1.09%, net NPA "
                                "0.07%; approved a ₹1.6 lakh crore FY26 borrowing plan.",
        "analyst_consensus": "Standalone Q4 FY26 net profit ₹6,315cr (+23.6% YoY); consolidated "
                              "(with REC) FY26 PAT ₹33,625cr; CRAR 23.44%, comfortably capitalized; "
                              "one of India's highest dividend-paying PSU NBFCs (₹18.55/share FY26).",
        "actionable_insight": "Alongside REC, the other systemically important pillar of India's "
                               "power-sector financing (PFC holds a 52.63% promoter stake in REC). A "
                               "planned PFC-REC merger, targeting an April 2027 effective date, would "
                               "create a single ~₹11.5 lakh crore financing entity -- a structural "
                               "story worth tracking alongside the near-term dividend/asset-quality "
                               "picture.",
        "financial_snapshot": {
            "revenue_cr": None, "revenue_yoy": None,
            "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": 6315, "pat_yoy": "Q4 FY26 standalone, +23.6% YoY",
            "period": "Q4/FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "PFC Q4 FY26: standalone profit up 24% to ₹6,315 crore; loan book crosses "
                      "₹11.53 lakh crore", "source": "Univest", "date": "2026-05-13", "score": 1,
             "url": "https://univest.in/blogs/pfc-q4-results-fy26-net-profit-may-13-2026"},
        ],
        "ir_link": "https://pfcindia.co.in/",
        "data_confidence": "high",
        "score_rationale": "Best-in-class asset quality (net NPA 0.07%) at India's largest power "
                            "NBFC, growing its RE book, with a structurally value-accretive merger "
                            "underway earns +2 fundamentals; sentiment held at +1 pending clarity on "
                            "merger execution risk and timeline.",
    },
    {
        "id": "REC",
        "name": "REC Limited",
        "ticker": "RECLTD.NS",
        "layer": "enablers",
        "market_cap_cr": None,
        "fundamentals_score": 2,
        "sentiment_score": 1,
        "overall_score": 2,
        "order_book_guidance": "Renewable energy loan book crossed ₹75,347 crore in FY26, up 30% "
                                "YoY; total standalone loan book ₹5.82 lakh crore (vs ₹5.66 lakh "
                                "crore prior quarter); targeting a tenfold increase in RE portfolio "
                                "to ₹3 lakh crore by 2030.",
        "analyst_consensus": "Record FY26 net profit of ₹16,282 crore; Q3 FY26 net profit ₹4,043 "
                              "crore (+3.94% total income growth); part of the same pending merger "
                              "with parent PFC targeting April 2027.",
        "actionable_insight": "The more RE-concentrated of the two big PSU power financiers -- its "
                               "renewable loan book growth rate (+30% YoY) is running faster than "
                               "PFC's, making REC the more direct read on renewable-specific credit "
                               "demand, while PFC remains the larger, more diversified balance sheet.",
        "financial_snapshot": {
            "revenue_cr": None, "revenue_yoy": None,
            "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": 16282, "pat_yoy": "FY26 full year, record",
            "period": "FY26 (year ended 31 Mar 2026)",
        },
        "recent_news": [
            {"title": "REC posts record FY2025-26 profit as renewable energy loan book surpasses "
                      "₹75,000 crore", "source": "SolarQuarter", "date": "2026-07-31", "score": 2,
             "url": "https://solarquarter.com/2026/07/31/rec-posts-record-fy2025-26-profit-as-renewable-energy-loan-book-surpasses-inr-75000-crore-strengthens-esg-leadership/"},
        ],
        "ir_link": "https://www.recindia.nic.in/investor-corner",
        "data_confidence": "high",
        "score_rationale": "Fastest RE loan-book growth of the two big power NBFCs plus record "
                            "profitability earns +2 fundamentals; sentiment held at +1 for the same "
                            "pending-merger execution-risk reason as PFC.",
    },
    {
        "id": "SECI",
        "name": "Solar Energy Corporation of India (SECI)",
        "ticker": None,  # Government-owned CPSU, not listed
        "layer": "enablers",
        "market_cap_cr": None,
        "fundamentals_score": 1,
        "sentiment_score": 1,
        "overall_score": 1,
        "order_book_guidance": "Awarded 11+ GW across solar/hybrid/wind/FDRE auctions in a single "
                                "February 2026 window; has now executed 60+ GW of cumulative Power "
                                "Sale Agreements (PSAs).",
        "analyst_consensus": "Not an equity/investable name -- scored here as a policy-execution "
                              "indicator (tendering cadence and tariff discovery), not a security.",
        "actionable_insight": "SECI's auction calendar is the single best forward-looking read on "
                               "developer competition and tariff trends: recent tariffs as low as "
                               "₹2.42/kWh (manufacturing-linked category) confirm intense bidding "
                               "competition, which is good for capacity growth but compresses future "
                               "project IRRs for the IPPs bidding into these tenders.",
        "financial_snapshot": {
            "revenue_cr": None, "revenue_yoy": None, "ebitda_cr": None, "ebitda_yoy": None,
            "pat_cr": None, "pat_yoy": None,
            "period": "Not applicable -- unlisted government nodal agency",
        },
        "recent_news": [
            {"title": "SECI awards over 11 GW renewable capacity across solar, hybrid, wind and "
                      "FDRE auctions", "source": "SolarQuarter", "date": "2026-02-18", "score": 1,
             "url": "https://solarquarter.com/2026/02/18/seci-awards-over-11-gw-renewable-capacity-across-solar-hybrid-wind-and-fdre-auctions/"},
        ],
        "ir_link": "https://www.seci.co.in/",
        "data_confidence": "high",
        "score_rationale": "Strong tendering cadence and record cumulative PSA execution earn a "
                            "Mildly Bullish policy-execution score; scored as an enabler indicator "
                            "rather than a fundamentals/sentiment investment call.",
    },
]

# ---------------------------------------------------------------------------
# Macro + policy indicators
# ---------------------------------------------------------------------------

MACRO_INDICATORS = [
    {
        "metric": "Total non-fossil installed capacity",
        "value": "283.46 GW (as on 31 Mar 2026); ~288 GW by Apr 2026",
        "score": 2,
        "source": "PIB / MNRE, 8 Apr 2026",
        "url": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2250039&lang=1&reg=3",
        "rationale": "FY26 non-fossil capacity addition of 55.3 GW was the highest ever in a single "
                     "year, and India hit >50% non-fossil installed capacity in June 2025 -- five "
                     "years ahead of its 2030 NDC target.",
    },
    {
        "metric": "Solar power installed capacity",
        "value": "150.26-157.05 GW (cumulative, Mar-Jun 2026 readings)",
        "score": 2,
        "source": "MNRE Physical Progress dashboard",
        "url": "https://mnre.gov.in/en/physical-progress/",
        "rationale": "Solar remains >50% of the RE mix and continues to be the fastest-scaling "
                     "segment, aided by ALMM-driven domestic capacity growth.",
    },
    {
        "metric": "Wind power installed capacity",
        "value": "56.09 GW (as on 31 Mar 2026)",
        "score": 1,
        "source": "PIB / MNRE, 8 Apr 2026",
        "url": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2250039&lang=1&reg=3",
        "rationale": "FY26 wind additions of 6.05 GW were the highest ever in a single year (vs 4.15 "
                     "GW the year before) -- a genuine acceleration, not just a high base effect.",
    },
    {
        "metric": "ALMM-listed module manufacturing capacity",
        "value": "~144 GW/annum (List-I); ~24 GW cell capacity enlisted under List-II",
        "score": 2,
        "source": "PIB (MNRE year-end review), 2026",
        "url": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2209478&reg=3&lang=1",
        "rationale": "Indigenous module manufacturing capacity grew ~99% YoY in CY2025 alone (~81 GW "
                     "added) -- the clearest evidence yet that domestic manufacturing policy is "
                     "translating into real capacity, not just announcements.",
    },
    {
        "metric": "Union Budget 2026-27: MNRE net allocation",
        "value": "₹32,915 crore (+30.1% YoY from ₹25,301 crore BE 2025-26)",
        "score": 2,
        "source": "Renewable Watch / Samco budget analysis",
        "url": "https://renewablewatch.in/2026/02/02/union-budget-2026-27-highlights-for-the-renewable-energy-sector/",
        "rationale": "A ~30% YoY step-up in budgetary support, with IREDA's own budgetary support up "
                     "15.4% to ₹40,065 crore, signals continued fiscal commitment even as the sector "
                     "moves from a 'planning' to an 'execution' phase.",
    },
    {
        "metric": "SECI tendering activity",
        "value": "11+ GW awarded in a single Feb-2026 auction window; 60+ GW cumulative PSAs executed",
        "score": 1,
        "source": "SolarQuarter",
        "url": "https://solarquarter.com/2026/02/18/seci-awards-over-11-gw-renewable-capacity-across-solar-hybrid-wind-and-fdre-auctions/",
        "rationale": "Tendering cadence is healthy, but tariff discovery as low as ₹2.42-3.13/kWh "
                     "signals intensifying developer competition, which caps this at Mildly Bullish "
                     "rather than outright Bullish (good for capacity growth, margin-compressing for "
                     "IPPs).",
    },
    {
        "metric": "IREDA loan book / sector credit flow",
        "value": "₹93,075 crore loan book (+22% YoY); ₹34,946 crore FY26 disbursements (+16%)",
        "score": 2,
        "source": "IREDA (company disclosure via multiple wires)",
        "url": "https://www.business-standard.com/companies/news/ireda-achieves-highest-ever-loan-sanctions-disbursements-in-fy26-126040100293_1.html",
        "rationale": "Record sanctions, disbursements, and loan book growth across the board confirm "
                     "credit conditions remain genuinely supportive of capex-heavy developers.",
    },
    {
        "metric": "National Green Hydrogen Mission budget",
        "value": "₹600 crore in 2026-27 (some sources cite ₹6 billion / doubled allocation)",
        "score": 0,
        "source": "Renewable Watch / Norton Rose Fulbright budget notes",
        "url": "https://renewablewatch.in/2026/02/02/union-budget-2026-27-highlights-for-the-renewable-energy-sector/",
        "rationale": "Directionally positive (allocation doubled YoY per some trackers) but still "
                     "small in absolute terms next to solar's ₹30,539 crore -- green hydrogen remains "
                     "an early-stage, not yet a scaled, part of the value chain. Scored Neutral "
                     "pending clearer electrolyser-capacity data.",
    },
    {
        "metric": "PM Surya Ghar: Muft Bijli Yojana (rooftop solar)",
        "value": "~26.19 lakh systems installed as of 19 Mar 2026; ₹17,968 crore CFA disbursed",
        "score": 1,
        "source": "IBEF renewable energy sector brief",
        "url": "https://www.ibef.org/industry/renewable-energy",
        "rationale": "Strong household-level adoption momentum (rooftop solar was ~36% of FY26 "
                     "distributed RE additions), directly benefiting rooftop-focused players like "
                     "Tata Power Solaroof.",
    },
]

# ---------------------------------------------------------------------------
# News, research & concall feed (separate from each company's recent_news --
# this is the sector-wide cross-cutting feed shown in its own tab)
# ---------------------------------------------------------------------------

NEWS_FEED = [
    {
        "title": "India ranks third globally in renewable energy installed capacity, overtakes Brazil",
        "source": "PIB (Ministry of New & Renewable Energy)",
        "date": "2026-04-08",
        "excerpt": "Union Minister Pralhad Joshi confirmed FY26 non-fossil capacity addition of 55.3 "
                   "GW -- the highest ever in a single year -- with total non-fossil capacity "
                   "reaching 283.46 GW as of 31 March 2026.",
        "score": 2,
        "url": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2250039&lang=1&reg=3",
    },
    {
        "title": "SECI awards over 11 GW of renewable capacity across solar, hybrid, wind and FDRE "
                 "auctions",
        "source": "SolarQuarter",
        "date": "2026-02-18",
        "excerpt": "Multiple ISTS tranches cleared in a single window, with manufacturing-linked "
                   "solar tariffs discovered as low as ₹2.42/kWh -- confirming both strong developer "
                   "appetite and intensifying tariff competition.",
        "score": 1,
        "url": "https://solarquarter.com/2026/02/18/seci-awards-over-11-gw-renewable-capacity-across-solar-hybrid-wind-and-fdre-auctions/",
    },
    {
        "title": "IREDA achieves highest-ever annual loan sanctions and disbursements in FY26",
        "source": "Business Standard (PTI)",
        "date": "2026-04-01",
        "excerpt": "Loan book grew 22% YoY to ₹93,075 crore; the subsidiary IREDA Global Green Energy "
                   "Finance IFSC received an inaugural BBB+/Stable international rating from "
                   "CareEdge Global, matching India's sovereign rating.",
        "score": 2,
        "url": "https://www.business-standard.com/companies/news/ireda-achieves-highest-ever-loan-sanctions-disbursements-in-fy26-126040100293_1.html",
    },
    {
        "title": "Union Budget 2026-27: MNRE allocation raised ~30% YoY to ₹32,915 crore",
        "source": "Renewable Watch",
        "date": "2026-02-02",
        "excerpt": "Solar-sector allocation rose to ₹30,539 crore; National Green Hydrogen Mission "
                   "funding was raised as well, though it remains a small fraction of the solar "
                   "outlay -- signalling the sector is moving from planning to execution phase.",
        "score": 1,
        "url": "https://renewablewatch.in/2026/02/02/union-budget-2026-27-highlights-for-the-renewable-energy-sector/",
    },
    {
        "title": "Adani Green Energy delivers record FY26 greenfield capacity addition of 5.1 GW",
        "source": "Adani Green Energy (company release)",
        "date": "2026-04-24",
        "excerpt": "Operational capacity grew 35% YoY to 19.3 GW with a 91% EBITDA margin on the "
                   "power-supply business, though management flagged a ₹1,300-1,500 crore FY26 "
                   "EBITDA hit from grid curtailment and lower merchant prices.",
        "score": 0,
        "url": "https://www.adanigreenenergy.com/newsroom/media-releases/adani-green-energy-delivers-highest-ever-greenfield-annual-capacity",
    },
    {
        "title": "Waaree Energies doubles EBITDA and PAT in FY26 but free cash flow turns sharply "
                 "negative",
        "source": "Saur Energy / ChartAlert",
        "date": "2026-04-30",
        "excerpt": "Revenue rose 84% to ₹26,537 crore and PAT doubled to ₹3,884 crore, but inventory "
                   "and receivables growth drove a large negative free-cash-flow swing -- a working-"
                   "capital story to watch into FY27.",
        "score": 1,
        "url": "https://www.saurenergy.com/solar-energy-news/fy26-results-waaree-energies-profit-doubles-on-strong-solar-demand-cash-flow-weakens-11780471",
    },
    {
        "title": "Suzlon Energy FY26 revenue jumps 54%, order book nears 5.9 GW",
        "source": "DSIJ / Business Today",
        "date": "2026-05-25",
        "excerpt": "Record India wind deliveries (2,456 MW for the year) and a PSU/C&I-heavy order "
                   "book underpin the print, though quarterly order inflow appeared to moderate, per "
                   "management commentary on the earnings call.",
        "score": 1,
        "url": "https://insights.dsij.in/dsijarticledetail/suzlon-energy-reports-strong-fy26-results-revenue-jumps-54-order-book-nears-59-gw-id021-57321",
    },
    {
        "title": "NTPC Green Energy exceeds its FY26 capacity-addition target, adds 6 GW",
        "source": "Multibagg market news",
        "date": "2026-04-02",
        "excerpt": "Beat its own 5 GW plan; guiding 8 GW additions in each of FY27 and FY28 en route "
                   "to parent NTPC's 60 GW renewable-by-2032 target.",
        "score": 1,
        "url": "https://www.multibagg.ai/market-pulse/articles/ntpc-green-fy26-capacity-addition-cmnhma27f000aql0jf4g6kagx",
    },
    {
        "title": "JSW Energy Q4 FY26: revenue +39%, EBITDA +72%, but net debt climbs to ~₹65,834 crore",
        "source": "Saur Energy",
        "date": "2026-05-12",
        "excerpt": "Strong operating growth from capacity additions and recent large acquisitions is "
                   "being funded with meaningfully higher leverage -- net debt-to-EBITDA (ex-CWIP) "
                   "stood at 5.2x as of 31 March 2026.",
        "score": 0,
        "url": "https://www.saurenergy.com/solar-energy-news/jsw-energy-reports-39-revenue-growth-in-q4-fy26-on-renewable-energy-expansion-11825311",
    },
    {
        "title": "Green Energy Index outshines Nifty in April 2026 (+22% vs +5.8%), but US anti-"
                 "dumping duties cloud the export-manufacturer outlook",
        "source": "Saur Energy",
        "date": "2026-05-01",
        "excerpt": "A custom 28-name green-energy index sharply outperformed the Nifty 50 in April "
                   "2026, but the piece also flags a preliminary US anti-dumping duty of ~123% and "
                   "countervailing duty of ~126% on India-origin solar cells/modules -- a real "
                   "overhang for export-exposed manufacturers like Waaree.",
        "score": 1,
        "url": "https://www.saurenergy.com/solar-energy-news/the-era-of-the-green-company-why-traditional-markets-are-old-news-11785910",
    },
]

# ---------------------------------------------------------------------------
# Data Sources & Transparency -- every source category used in this build
# ---------------------------------------------------------------------------

DATA_SOURCES = {
    "Government / Regulatory": [
        {"name": "MNRE -- Physical Progress (installed capacity)", "url": "https://mnre.gov.in/en/physical-progress/", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "MNRE -- Year-wise Achievements", "url": "https://mnre.gov.in/en/year-wise-achievement/", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "PIB -- MNRE press releases", "url": "https://www.pib.gov.in/", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "SECI -- Tenders & press releases", "url": "https://www.seci.co.in/", "last_fetched": "2026-07-09", "status": "OK (tender list is JS-rendered -- see Limitations)"},
        {"name": "CEA -- Monthly installed capacity report", "url": "https://cea.nic.in/", "last_fetched": "Not fetched this pass", "status": "Not verified -- fetch before relying on exact CEA figures"},
        {"name": "IREDA -- Investor disclosures", "url": "https://www.ireda.in/investors-section", "last_fetched": "2026-07-09", "status": "OK (via wire coverage of company filings)"},
        {"name": "ICED (NITI Aayog) -- Power sector data platform", "url": "https://iced.niti.gov.in/energy/electricity/generation", "last_fetched": "2026-07-09", "status": "OK"},
    ],
    "Company IR / Filings": [
        {"name": "Adani Green Energy -- Investor Relations", "url": "https://www.adanigreenenergy.com/investors", "last_fetched": "2026-07-09", "status": "OK (Q4 FY26 PDF release fetched)"},
        {"name": "Suzlon Energy -- Investors", "url": "https://www.suzlon.com/investors", "last_fetched": "2026-07-09", "status": "OK (via wire coverage)"},
        {"name": "Waaree Energies -- Investors", "url": "https://www.waaree.com/investors", "last_fetched": "2026-07-09", "status": "OK (via company press release)"},
        {"name": "Tata Power -- Investor Hub", "url": "https://www.tatapower.com/investor-hub", "last_fetched": "2026-07-09", "status": "OK (BRSR filing referenced)"},
        {"name": "JSW Energy -- Investors", "url": "https://www.jswenergy.in/investors", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "Inox Wind -- Investor Relations", "url": "https://www.inoxwind.com/investor-relation", "last_fetched": "2026-07-09", "status": "OK (via wire coverage of Q3 FY26 call)"},
        {"name": "NTPC Green Energy -- Investors", "url": "https://www.ntpcgreenenergy.com/investors", "last_fetched": "Not fetched this pass", "status": "Capacity data verified via press coverage; full P&L not independently pulled"},
        {"name": "Premier Energies -- Investors", "url": "https://www.premierenergies.com/investors/", "last_fetched": "Not fetched this pass", "status": "Revenue/PAT from peer-ranking disclosure only -- verify full filing"},
        {"name": "Borosil Renewables -- Investors", "url": "https://borosilrenewables.com/investors", "last_fetched": "Not fetched this pass", "status": "Strategic positioning verified; full FY26 P&L NOT verified"},
        {"name": "Sterling and Wilson RE -- Investors", "url": "https://www.sterlingandwilsonre.com/investors", "last_fetched": "Not fetched this pass", "status": "DATA GAP -- not verified this pass, refresh before use"},
        {"name": "ReNew Energy Global -- Investor Relations", "url": "https://www.renew.com/investor-relations/", "last_fetched": "Not fetched this pass", "status": "DATA GAP -- not verified this pass, refresh before use"},
        {"name": "Torrent Power -- Investors", "url": "https://www.torrentpower.com/investor.php", "last_fetched": "2026-08-08", "status": "OK (FY26 + Q4 results fetched)"},
        {"name": "ACME Solar Holdings -- Investors", "url": "https://www.acmesolar.in/", "last_fetched": "2026-08-08", "status": "OK (Q4/FY26 investor presentation referenced)"},
        {"name": "Vikram Solar -- Investors", "url": "https://www.vikramsolar.com/investors/", "last_fetched": "2026-08-08", "status": "OK (via wire coverage)"},
        {"name": "Saatvik Green Energy", "url": "https://saatvikgroup.com/", "last_fetched": "2026-08-08", "status": "OK (via wire coverage; recently IPO'd)"},
        {"name": "PFC -- Investor presentations", "url": "https://pfcindia.co.in/", "last_fetched": "2026-08-08", "status": "OK"},
        {"name": "REC Limited -- Investor Corner", "url": "https://www.recindia.nic.in/investor-corner", "last_fetched": "2026-08-08", "status": "OK (via wire coverage)"},
        {"name": "Emmvee Photovoltaic Power", "url": None, "last_fetched": "Not fetched this pass", "status": "DATA GAP -- ticker/listing status unconfirmed, verify before use"},
        {"name": "Oswal Pumps -- Investors", "url": None, "last_fetched": "2026-08-08", "status": "OK (via wire coverage); no direct IR URL confirmed"},
    ],
    "Valuation, Ownership & Macro-Sensitivity Sources": [
        {"name": "CSIMarket -- Renewable Energy industry valuation multiples", "url": "https://csimarket.com/Industry/industry_valuation_ttm.php?ind=605", "last_fetched": "2026-08-08", "status": "OK"},
        {"name": "Phoenix Strategy Group -- global RE public comps", "url": "https://www.phoenixstrategy.group/blog/largest-renewable-energy-public-comps-by-multiples", "last_fetched": "2026-08-08", "status": "OK"},
        {"name": "Equitymaster -- FII/DII stake-change screens", "url": "https://www.equitymaster.com/", "last_fetched": "2026-08-08", "status": "OK"},
        {"name": "MoneyWorks4Me -- IREDA valuation/shareholding", "url": "https://www.moneyworks4me.com/", "last_fetched": "2026-08-08", "status": "OK"},
        {"name": "CEIC / RBI -- USD/INR reference rate", "url": "https://www.ceicdata.com/en/india/foreign-exchange-rate-reserve-bank-of-india/foreign-exchange-rate-rbi-reference-rate-us-dollars", "last_fetched": "2026-08-08", "status": "OK"},
        {"name": "MUFG Research -- RBI rupee-defense measures", "url": "https://www.mufgresearch.com/", "last_fetched": "2026-08-08", "status": "OK"},
        {"name": "pv magazine / OPIS -- polysilicon pricing", "url": "https://www.pv-magazine-india.com/", "last_fetched": "2026-08-08", "status": "OK"},
        {"name": "SurgePV -- global solar module pricing & duty rates", "url": "https://www.surgepv.com/", "last_fetched": "2026-08-08", "status": "OK"},
        {"name": "SEBI order coverage (Gensol Engineering case)", "url": "https://www.business-standard.com/markets/news/sebi-confirms-ban-on-gensol-jaggi-brothers-in-fund-diversion-case-125073001584_1.html", "last_fetched": "2026-08-08", "status": "OK -- used to justify deliberate exclusion, not inclusion"},
        {"name": "Trendlyne / Screener.in -- full company-by-company multiples grid", "url": "https://trendlyne.com/", "last_fetched": "Not fetched this pass", "status": "Recommend a paid connector for daily-refreshed P/E, EV/EBITDA, and shareholding data across all 23 names"},
    ],
    "Research Houses / Aggregators": [
        {"name": "Saur Energy", "url": "https://www.saurenergy.com/", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "SolarQuarter", "url": "https://solarquarter.com/", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "Renewable Watch", "url": "https://renewablewatch.in/", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "Mercom India", "url": "https://www.mercomindia.com/", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "pv magazine India", "url": "https://www.pv-magazine-india.com/", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "IBEF -- Renewable Energy sector brief", "url": "https://www.ibef.org/industry/renewable-energy", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "Trendlyne (analyst views/scores)", "url": "https://trendlyne.com/", "last_fetched": "Not fetched this pass", "status": "Recommend enabling via a paid data connector for live analyst-consensus data"},
        {"name": "Moneycontrol", "url": "https://www.moneycontrol.com/", "last_fetched": "Not fetched this pass", "status": "Recommend enabling for live news/concall-summary ingestion"},
    ],
    "Financial News": [
        {"name": "Business Standard", "url": "https://www.business-standard.com/", "last_fetched": "2026-07-09", "status": "OK"},
        {"name": "Economic Times", "url": "https://economictimes.indiatimes.com/", "last_fetched": "Not fetched this pass", "status": "Not queried this pass -- add to next refresh"},
        {"name": "Business Today", "url": "https://www.businesstoday.in/", "last_fetched": "2026-07-09", "status": "OK"},
    ],
}

METHODOLOGY_NOTE = """
**How scores are built**

Every company's *Overall Score* is a weighted blend of a **Fundamentals Score** (60%) and a
**Sentiment/News Score** (40%) -- see `scoring.blend_fundamental_sentiment()`. Fundamentals
draws on revenue/EBITDA/PAT growth, order-book coverage, balance-sheet leverage, and capacity
execution against guidance. Sentiment draws on analyst consensus, recent stock-price action
relative to the print, and qualitative management commentary from earnings calls.

Layer-level and sector-level scores are **simple averages** of their constituent company
scores (see `scoring.aggregate()`) -- not hand-picked. If you disagree with a constituent's
weight in the layer average, the fix is to add/remove/re-score companies in `data_config.py`,
not to override the aggregate.

**How conflicts are resolved**

Where a company shows strong fundamentals but weak sentiment (or vice versa) -- e.g. Adani
Green's excellent operating execution vs. its leverage/governance overhang, or Suzlon's
strong print vs. one-year share-price underperformance -- this app does **not** average
away the tension. Both legs are shown separately (Fundamentals Score, Sentiment Score) in
the Company Grid so you can see *why* the overall score landed where it did, and the
`score_rationale` field spells out the reasoning in one or two sentences.

**How forward-looking statements are scored**

Management guidance (e.g. "targeting 50 GW by 2030", "FY27 EBITDA guided at ₹7,000-7,700
crore") is treated as an input to the Fundamentals Score only when it is specific, recent,
and consistent with a track record of hitting prior guidance (e.g. NTPC Green beating its
own FY26 target). Vague or repeatedly-missed guidance is not scored as if it were fact.

**Data confidence flags**

Every company record carries a `data_confidence` field (`high` / `moderate` / `low`). Two
constituents (Sterling and Wilson RE, ReNew Energy Global) are flagged `low` because this
research pass could not independently verify a full FY26 quarterly filing for them --
their scores are deliberately held at Neutral (0) rather than guessed, and this is
surfaced in the UI, not hidden.

**Valuation, ownership, and risk-factor overlays (market_context.py)**

Valuation multiples, promoter/FII/DII ownership trends, and the currency/input-cost/
competitive-regulatory layer live in a separate module (`market_context.py`), not in each
company's record in `data_config.py`. This is deliberate: these are sector-wide sensitivities
and comps-based judgments, not per-company facts, and most were only verifiable for a subset
of the 23 constituents (see `VALUATION_FRAMEWORK["coverage_note"]`). A company's absence from
`VALUATION_FRAMEWORK["company_snapshots"]` means "not verified this pass," not "fairly valued."

**Universe inclusion/exclusion rule**

Every company in this dashboard passed a basic governance screen -- no unresolved regulator
fraud findings against promoters. Gensol Engineering was researched and deliberately excluded
on this basis (see `RISK_FACTORS["competitive_landscape"]["governance_case_study"]`); it is
documented rather than silently omitted so the exclusion itself is auditable.

**Refresh cadence**

This is a seed dataset from a deep-research pass on {research_date}. Company fundamentals
move every quarter (results seasons: late Jan/early Feb, late Apr/early May, late Jul/early
Aug, late Oct/early Nov for most Indian listed companies). Re-run the research step -- or
wire up the optional agentic refresh described in README.md -- before using this for live
client advice.
""".format(research_date=TOP_LEVEL["last_deep_research"])


def get_last_updated_display() -> str:
    """Human-friendly 'last updated' string for the top banner."""
    try:
        dt = datetime.strptime(TOP_LEVEL["last_deep_research"], "%Y-%m-%d")
        return dt.strftime("%d %b %Y")
    except Exception:
        return TOP_LEVEL["last_deep_research"]

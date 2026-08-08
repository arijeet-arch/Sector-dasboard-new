# ⚡ Indian Renewable Energy — Sector Intelligence Dashboard

A single-page Streamlit dashboard for the Indian Solar + Wind + Green Hydrogen value chain:
one screen for macro + micro + value-chain health, a 6-level score on every data point, and
a final aggregated call (Go Long / Accumulate / Hold / Reduce / Book Profits / Go Short) with
conviction and rationale. Styled in Alpha Capital's navy/gold house palette.

Covers **23 companies** across all four value-chain layers, plus two additional analytical
layers: a **Valuation & Ownership** tab (P/E, EV/EBITDA benchmarks, promoter/FII/DII trends)
and a **Risk Factors** tab (currency & rate sensitivity, input-cost trends, competitive/
regulatory landscape — including a deliberate, documented exclusion of a company under an
active SEBI fraud order).

Built from two real deep-research passes (web search across MNRE/PIB/SECI/IREDA/PFC/REC
disclosures and company FY26 results) in July and August 2026 — see `data_config.py` and
`market_context.py` for full provenance, and the in-app **Data Sources & Transparency** tab
for every source link and its last-fetched status.

---

## 1. Setup & run

```bash
# 1. Create and activate a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run it
streamlit run app.py
```

Streamlit will open the dashboard at `http://localhost:8501`.

### Optional: enable the "Ask the AI Analyst" chat

The sidebar's AI analyst expander calls the Anthropic API. It works with **no key** (the rest
of the dashboard is fully static/seed-data and needs no API access at all) — the chat feature
simply prompts you for a key if you try to use it. To pre-configure one:

```bash
# Option A: environment variable
export ANTHROPIC_API_KEY="sk-ant-..."

# Option B: Streamlit secrets file
mkdir -p .streamlit
echo 'ANTHROPIC_API_KEY = "sk-ant-..."' > .streamlit/secrets.toml
```

Get a key at https://console.anthropic.com/. The app defaults to `model="claude-sonnet-5"`
in the `client.messages.create(...)` call inside the sidebar's "Ask" button handler in
`app.py` — change that string if you want a different model.

### Optional: enable live prices / sparklines

Company detail sparklines and the "Refresh All Data" button attempt a live `yfinance` fetch
(NSE tickers, suffixed `.NS`). This needs outbound network access to Yahoo Finance. If it's
unavailable (offline, corporate firewall, etc.) the app shows an honest "unavailable" message
rather than a fake chart — nothing breaks.

---

## 2. What's real vs. what's a placeholder

| Element | Status |
|---|---|
| Macro indicators (capacity, budget, IREDA, SECI, ALMM/PLI figures) | **Real**, sourced July–August 2026 — see Data Sources tab |
| Company financials (revenue/EBITDA/PAT, order books) | **Real** for 20 of 23 constituents; 3 are explicitly flagged `data_confidence: "low"` or `"moderate"` (Sterling & Wilson RE, ReNew Energy Global, Emmvee — ticker unconfirmed) because this pass could not verify a full FY26 filing or listing status — see each `score_rationale` |
| Scores (-3..+2) | Built by a documented rule (`scoring.blend_fundamental_sentiment`, 60% fundamentals / 40% sentiment) applied to the real data above — not hand-picked to hit a target |
| Valuation multiples & ownership trends (`market_context.py`) | **Real but partial** — verified P/E, EV/EBITDA, or promoter/FII/DII figures for 4 of 23 names (IREDA, Premier Energies, Adani Green, Torrent Power) plus real sector-level benchmarks. The rest need a paid data pull — see the tab's `coverage_note` |
| Currency / input-cost / competitive-regulatory risk factors | **Real**, sourced August 2026 (USD/INR, RBI rate stance, polysilicon pricing, India's BCD cut, US AD/CVD duties) — framed as sensitivities, not fabricated company-level scores |
| Governance exclusion (Gensol Engineering) | **Real** — researched and deliberately excluded over an active SEBI fraud order, documented rather than silently omitted |
| Live price sparklines / "Refresh" | **Real hook** (yfinance) — works if you have network access; degrades gracefully if not |
| "Ask the AI Analyst" | **Real** Anthropic API call, grounded in the full dashboard including valuation/risk data (see `build_ai_context()`) — needs your own API key |
| PDF / Excel export | **Real** files generated on the fly from live app state, including all 23 companies |

---

## 3. Adapting this to a different sector

Everything sector-specific lives in **`data_config.py`** plus **`market_context.py`** for the
valuation/ownership and risk-factor overlays. `app.py` and `scoring.py` never hard-code sector
logic — they only read from `TOP_LEVEL`, `VALUE_CHAIN_LAYERS`, `COMPANIES`, `MACRO_INDICATORS`,
`NEWS_FEED`, `DATA_SOURCES` (in `data_config.py`) and `VALUATION_FRAMEWORK`, `RISK_FACTORS`
(in `market_context.py`).

To point the whole app at a new sector (e.g. Indian Pharma, EV value chain, Specialty
Chemicals):

1. Duplicate `data_config.py` and `market_context.py` (or edit them in place).
2. Update `TOP_LEVEL` (sector name, overall score, final call, drivers/risks).
3. Redefine `VALUE_CHAIN_LAYERS` with your sector's actual chain (e.g. for pharma: API
   manufacturing → formulation → distribution/CDMO → regulatory bodies).
4. Rebuild the `COMPANIES` list (this dashboard covers 23 — 12-25 is a good range) using the
   **same dict shape** — every field in the Waaree/Suzlon/IREDA examples is required by
   `app.py`'s rendering code.
5. Rebuild `MACRO_INDICATORS`, `NEWS_FEED`, and `DATA_SOURCES` the same way.
6. Rebuild `market_context.py`'s `VALUATION_FRAMEWORK` and `RISK_FACTORS` with your sector's
   own valuation benchmarks and macro sensitivities — and keep the same discipline: real,
   sourced data only, with a `coverage_note` honest about what wasn't verified.
7. Do the research the same way this one was built: web search the regulator, the exchange
   filings, and 2-3 trusted trackers per company; keep direct source URLs; flag anything you
   couldn't verify with `data_confidence: "low"` instead of guessing.

`app.py` will pick up the new sector automatically — no changes needed there unless you want
to change the UI itself.

---

## 4. Limitations & things to know before relying on this for client work

- **This is a seed dataset from one research pass (see `TOP_LEVEL["last_deep_research"]`),
  not a live feed.** Company fundamentals move every quarter (results seasons roughly:
  late Jan/early Feb, late Apr/early May, late Jul/early Aug, late Oct/early Nov for most
  Indian listed companies). Re-run the research step before using this for real client advice.
- **JS-heavy government sites** (SECI's tender portal, some MNRE sub-pages) can't be reliably
  scraped by a simple fetch — the seed data uses press coverage of these instead of scraping
  the portals directly. If you wire up automated scraping, expect to need a headless-browser
  tool for these specific sites.
- **Paywalled research** (Trendlyne analyst scores, some broker notes) isn't included — the
  Data Sources tab flags these as "recommend enabling via a paid data connector."
  Nothing in this app fabricates a paywalled source's content.
- **Two companies are flagged low-confidence on purpose** (Sterling & Wilson RE, ReNew Energy
  Global) — their fundamentals/sentiment scores are deliberately held at Neutral (0) rather
  than guessed. Don't quote hard numbers for these two without your own verification pass.
- **Rate limits**: if you wire up yfinance for many tickers on every page load, you may hit
  Yahoo's informal rate limits. The current code only re-fetches on an explicit "Refresh"
  click, and caches for 15 minutes (`ttl=900`) in between.
- **Ethical/compliance note**: this tool is a research aid for a SEBI-registered advisory
  workflow, not a substitute for it. Every number ships with a source link specifically so a
  human analyst can verify before it reaches a client deck — treat the scores as a
  structured starting point for judgment, not a final answer.

---

## 5. Future enhancements

**Agentic upgrade path (the "team of 10 analysts" version).** Today, scoring and news
curation happen in the research pass that built `data_config.py`. To make this fully
autonomous on every "Refresh" click, add a three-agent pipeline (CrewAI or LangGraph both
work well for this):

- **Researcher Agent** — given the `DATA_SOURCES` list, runs fresh web searches per source
  category and returns raw snippets + URLs (swap in Tavily or SerpAPI here for
  programmatic search instead of manual research).
- **Scorer Agent** — given a company's raw snippets + its previous score/rationale, calls the
  Anthropic API with a structured-JSON prompt (`"Return ONLY JSON: {fundamentals_score: int
  -3..2, sentiment_score: int -3..2, rationale: str}"`) to re-score it, explicitly told to
  flag `data_confidence: "low"` rather than guess when evidence is thin.
- **Synthesizer Agent** — re-runs `scoring.aggregate()` across the updated companies to
  refresh layer/sector scores, and calls the Anthropic API once more to redraft
  `key_drivers`/`key_risks`/`call_rationale` from the updated evidence.

Wire the three agents behind the existing "🔄 Refresh All Data" button (there's already a
`st.progress` bar and a cache-clearing call sitting there, ready to host a longer-running job).

**Other ideas**: persist scores to a small SQLite/Postgres store so score *history* becomes
its own chart (was this name upgraded or downgraded over time?); a scheduled (cron/Airflow)
nightly refresh instead of manual button clicks; nicer PDF export via WeasyPrint + an HTML/CSS
template instead of fpdf2's programmatic layout, if you want the one-pager to visually match
a specific house style (e.g. navy/gold branding for a client-facing deliverable).

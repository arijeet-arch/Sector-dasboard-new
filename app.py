"""
app.py
------
Indian Renewable Energy -- Sector Intelligence Dashboard

A single-page Streamlit app: one big picture of the sector's macro, micro,
and value-chain health, with a 6-level score on every data point and a
final aggregated call at the top.

Run:
    streamlit run app.py

See README.md for setup, API-key configuration (optional AI analyst chat +
optional live price refresh), and instructions for pointing this whole app
at a different sector.
"""

from __future__ import annotations

import io
import os
from datetime import datetime

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import data_config as cfg
import market_context as mkt
import scoring as sc

# =============================================================================
# PAGE CONFIG + GLOBAL CSS  (dark finance theme: navy/charcoal base, green =
# bullish, red/amber = bearish -- per the brief)
# =============================================================================

st.set_page_config(
    page_title="RE Sector Intelligence Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
    :root {
        --ac-bg: #0a1526;         /* deep navy background */
        --ac-card: #101f36;       /* card background */
        --ac-card-alt: #14293f;   /* slightly lighter card / hover */
        --ac-border: #2c3f5a;     /* navy-gray border */
        --ac-gold: #c5a253;       /* primary gold accent */
        --ac-gold-soft: #ddc385;  /* lighter gold for links/hover */
        --ac-text: #ece6d6;       /* warm off-white body text */
        --ac-text-dim: #a79f8c;   /* muted warm gray secondary text */
    }
    .stApp { background-color: var(--ac-bg); color: var(--ac-text); }
    section[data-testid="stSidebar"] { background-color: #081221; border-right: 1px solid var(--ac-border); }
    h1, h2, h3, h4 { color: var(--ac-gold-soft) !important; font-family: 'Georgia', 'Times New Roman', serif;
                     letter-spacing: 0.01em; }
    p, li, span, label, div { font-family: 'Calibri', 'Segoe UI', sans-serif; }
    a { color: var(--ac-gold-soft) !important; }

    /* Streamlit tab labels in the house serif, gold underline on the active tab */
    button[data-baseweb="tab"] { font-family: 'Georgia', serif; color: var(--ac-text-dim); }
    button[data-baseweb="tab"][aria-selected="true"] { color: var(--ac-gold-soft) !important; }
    div[data-baseweb="tab-highlight"] { background-color: var(--ac-gold) !important; }

    .final-call-box {
        background: linear-gradient(135deg, #0d1c30 0%, #16283f 100%);
        border: 1px solid var(--ac-border);
        border-left: 6px solid var(--call-color, var(--ac-gold));
        border-radius: 6px;
        padding: 18px 22px;
        margin-bottom: 10px;
    }
    .metric-card {
        background: var(--ac-card);
        border: 1px solid var(--ac-border);
        border-radius: 6px;
        padding: 14px 16px;
        height: 100%;
    }
    .layer-card {
        background: var(--ac-card);
        border: 1px solid var(--ac-border);
        border-radius: 8px;
        padding: 16px 18px;
        margin-bottom: 14px;
    }
    .chip {
        display: inline-block;
        background: var(--ac-card-alt);
        border: 1px solid var(--ac-border);
        border-radius: 999px;
        padding: 3px 10px;
        margin: 3px 4px 3px 0;
        font-size: 0.80rem;
        color: var(--ac-text);
    }
    .small-muted { color: var(--ac-text-dim); font-size: 0.82rem; }
    .source-link { color: var(--ac-gold-soft); text-decoration: none; font-size: 0.82rem; }
    .data-gap { color: #d38b4a; font-weight: 600; font-size: 0.78rem; }
    .gold-rule { border: none; border-top: 1px solid var(--ac-border); margin: 6px 0 14px 0; }
    hr { border-color: var(--ac-border); }
    table { font-size: 0.88rem; }

    /* Buttons: gold outline on the primary "Refresh" / "Ask" actions */
    button[kind="primary"] { background-color: var(--ac-gold) !important; color: #0a1526 !important;
                              border: none !important; font-weight: 600; }
    button[kind="primary"]:hover { background-color: var(--ac-gold-soft) !important; }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# =============================================================================
# SESSION STATE INIT
# =============================================================================

if "last_refreshed" not in st.session_state:
    st.session_state.last_refreshed = cfg.get_last_updated_display()
if "selected_company" not in st.session_state:
    st.session_state.selected_company = None
if "price_cache" not in st.session_state:
    st.session_state.price_cache = {}
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# =============================================================================
# DATA HELPERS  (cached; the manual "Refresh" button clears these caches)
# =============================================================================

@st.cache_data(ttl=3600, show_spinner=False)
def load_companies_df() -> pd.DataFrame:
    rows = []
    for c in cfg.COMPANIES:
        rows.append({
            "id": c["id"],
            "Company": c["name"],
            "Ticker": c.get("ticker") or "—",
            "Layer": next(l["name"] for l in cfg.VALUE_CHAIN_LAYERS if l["id"] == c["layer"]),
            "layer_id": c["layer"],
            "Market Cap (₹cr)": c.get("market_cap_cr"),
            "Fundamentals": c["fundamentals_score"],
            "Sentiment": c["sentiment_score"],
            "Overall": c["overall_score"],
            "Order Book / Guidance": c["order_book_guidance"],
            "Analyst Consensus": c["analyst_consensus"],
            "Actionable Insight": c["actionable_insight"],
            "Data Confidence": c.get("data_confidence", "unspecified"),
        })
    return pd.DataFrame(rows)


def company_type(layer_id: str) -> str:
    return {
        "upstream": "Manufacturer",
        "midstream": "EPC / Hybrid Developer",
        "downstream": "IPP / Utility",
        "enablers": "Financier / Policy Body",
    }.get(layer_id, "Other")


@st.cache_data(ttl=900, show_spinner=False)
def try_fetch_price_history(ticker: str):
    """
    OPTIONAL LIVE HOOK: attempts a real yfinance fetch for a 3-month daily
    close-price series. Returns None (not fake data) if yfinance isn't
    installed, the ticker doesn't resolve, or there's no network access --
    the UI shows an honest 'unavailable' message rather than a synthetic chart.
    """
    if not ticker or ticker == "—":
        return None
    try:
        import yfinance as yf
        hist = yf.Ticker(ticker).history(period="3mo")
        if hist is None or hist.empty:
            return None
        return hist["Close"]
    except Exception:
        return None


def build_excel_export(companies_df: pd.DataFrame) -> bytes:
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        companies_df.drop(columns=["id", "layer_id"], errors="ignore").to_excel(
            writer, sheet_name="Companies", index=False)
        pd.DataFrame(cfg.MACRO_INDICATORS).to_excel(writer, sheet_name="Macro Indicators", index=False)
        pd.DataFrame(cfg.NEWS_FEED).to_excel(writer, sheet_name="News Feed", index=False)
        pd.DataFrame([cfg.TOP_LEVEL]).to_excel(writer, sheet_name="Sector Summary", index=False)
    return buf.getvalue()


def build_pdf_onepager() -> bytes:
    """Builds a compact one-page PDF summary. Falls back gracefully if fpdf2
    isn't installed (returns None; caller shows an install hint).

    NOTE: every cell()/multi_cell() call below passes explicit new_x/new_y
    (fpdf2's XPos/YPos enums). Without this, multi_cell(width=0, ...) leaves
    the cursor at the RIGHT margin rather than resetting to the left margin,
    and the next call raises "Not enough horizontal space to render a single
    character" -- confirmed by direct testing against fpdf2 in this repo.
    """
    try:
        from fpdf import FPDF
        from fpdf.enums import XPos, YPos
    except ImportError:
        return None

    LM, NEXT = XPos.LMARGIN, YPos.NEXT

    def safe(text) -> str:
        """fpdf2's built-in base14 fonts (Helvetica/Times/Courier) only support
        latin-1 -- the ₹ symbol and some typographic punctuation used elsewhere
        in this app's copy (en/em dashes, curly quotes, arrows) will raise
        FPDFUnicodeEncodingException otherwise. Transliterate the common cases
        and fall back to 'replace' for anything else, rather than crashing the
        export or silently dropping the rupee amounts."""
        if text is None:
            return ""
        text = str(text)
        for k, v in {
            "₹": "Rs ", "–": "-", "—": "-", "‘": "'", "’": "'",
            "“": '"', "”": '"', "→": "->", "…": "...", "×": "x", "•": "-",
        }.items():
            text = text.replace(k, v)
        return text.encode("latin-1", errors="replace").decode("latin-1")

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.multi_cell(0, 8, safe(cfg.TOP_LEVEL["sector_name"]), new_x=LM, new_y=NEXT)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(90, 90, 90)
    pdf.multi_cell(0, 6, safe(f"As of {cfg.get_last_updated_display()}"), new_x=LM, new_y=NEXT)
    pdf.ln(2)

    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Helvetica", "B", 13)
    call_line = (f"{cfg.TOP_LEVEL['final_call']}  |  Conviction: {cfg.TOP_LEVEL['conviction']}  |  "
                 f"Score: {cfg.TOP_LEVEL['overall_score']:+d} ({sc.label_for(cfg.TOP_LEVEL['overall_score'])})")
    pdf.multi_cell(0, 8, safe(call_line), new_x=LM, new_y=NEXT)
    pdf.set_font("Helvetica", "", 9)
    pdf.multi_cell(0, 5, safe(cfg.TOP_LEVEL["call_rationale"]), new_x=LM, new_y=NEXT)
    pdf.ln(2)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Key Drivers", new_x=LM, new_y=NEXT)
    pdf.set_font("Helvetica", "", 9)
    for d in cfg.TOP_LEVEL["key_drivers"]:
        pdf.multi_cell(0, 5, safe(f"- {d}"), new_x=LM, new_y=NEXT)
    pdf.ln(1)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Key Risks", new_x=LM, new_y=NEXT)
    pdf.set_font("Helvetica", "", 9)
    for r in cfg.TOP_LEVEL["key_risks"]:
        pdf.multi_cell(0, 5, safe(f"- {r}"), new_x=LM, new_y=NEXT)
    pdf.ln(2)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Company Scores (Overall)", new_x=LM, new_y=NEXT)
    pdf.set_font("Helvetica", "", 8)
    for c in cfg.COMPANIES:
        line = f"{c['name']:<45} {c['overall_score']:+d}  {sc.label_for(c['overall_score'])}"
        pdf.cell(0, 5, safe(line), new_x=LM, new_y=NEXT)

    out = pdf.output()
    return bytes(out)


def build_ai_context() -> str:
    """Flattens the sector config into a compact text blob for the AI analyst's
    system context -- keeps this well under typical context limits."""
    lines = [
        f"SECTOR: {cfg.TOP_LEVEL['sector_name']}",
        f"OVERALL SCORE: {cfg.TOP_LEVEL['overall_score']:+d} ({sc.label_for(cfg.TOP_LEVEL['overall_score'])})",
        f"FINAL CALL: {cfg.TOP_LEVEL['final_call']} (Conviction: {cfg.TOP_LEVEL['conviction']})",
        f"RATIONALE: {cfg.TOP_LEVEL['call_rationale']}",
        "KEY DRIVERS: " + " | ".join(cfg.TOP_LEVEL["key_drivers"]),
        "KEY RISKS: " + " | ".join(cfg.TOP_LEVEL["key_risks"]),
        "", "COMPANIES:",
    ]
    for c in cfg.COMPANIES:
        lines.append(
            f"- {c['name']} ({c['layer']}): Overall {c['overall_score']:+d}, "
            f"Fundamentals {c['fundamentals_score']:+d}, Sentiment {c['sentiment_score']:+d}. "
            f"{c['score_rationale']} Order book/guidance: {c['order_book_guidance']}"
        )
    lines.append("\nMACRO INDICATORS:")
    for m in cfg.MACRO_INDICATORS:
        lines.append(f"- {m['metric']}: {m['value']} (score {m['score']:+d}) -- {m['rationale']}")

    lines.append("\nVALUATION FRAMEWORK: " + mkt.VALUATION_FRAMEWORK["coverage_note"])
    id_to_name = {c["id"]: c["name"] for c in cfg.COMPANIES}
    for s in mkt.VALUATION_FRAMEWORK["company_snapshots"]:
        lines.append(f"- {id_to_name.get(s['company_id'], s['company_id'])} valuation/ownership "
                      f"(as of {s['as_of']}): {s['trend_note']}")

    lines.append("\nRISK FACTORS (currency, input costs, competitive/regulatory landscape):")
    for key in ("currency_and_rates", "input_costs", "competitive_landscape"):
        block = mkt.RISK_FACTORS[key]
        lines.append(f"- {block['title']} (net read: {block['read']}): {block['sector_impact']}")
    gcs = mkt.RISK_FACTORS["competitive_landscape"]["governance_case_study"]
    lines.append(f"- GOVERNANCE EXCLUSION: {gcs['company']} -- {gcs['summary']}")

    return "\n".join(lines)


# =============================================================================
# SIDEBAR: FILTERS + EXPORT + AI ANALYST
# =============================================================================

with st.sidebar:
    st.markdown("### ⚡ RE Sector Dashboard")
    st.caption(f"Last updated: {st.session_state.last_refreshed}")

    st.markdown("#### 🔍 Filters")
    layer_options = {l["name"]: l["id"] for l in cfg.VALUE_CHAIN_LAYERS}
    selected_layer_names = st.multiselect(
        "Value chain layer", options=list(layer_options.keys()),
        default=list(layer_options.keys()),
    )
    selected_layers = [layer_options[n] for n in selected_layer_names]

    min_score = st.slider(
        "Minimum overall score", min_value=-3, max_value=2, value=-3, step=1,
        help="Hide companies/news scored below this threshold.",
    )

    type_options = ["Manufacturer", "EPC / Hybrid Developer", "IPP / Utility", "Financier / Policy Body"]
    selected_types = st.multiselect("Company type", options=type_options, default=type_options)

    horizon = st.selectbox(
        "Time horizon", ["Short-term (0-6 mo)", "Medium-term (6-18 mo)", "Structural (2-5 yr)"],
        index=2,
    )

    st.markdown("---")
    st.markdown("#### 📤 Export")
    companies_df_for_export = load_companies_df()
    st.download_button(
        "⬇️ Excel (all scores + data)",
        data=build_excel_export(companies_df_for_export),
        file_name="re_sector_dashboard_export.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        width="stretch",
    )
    pdf_bytes = build_pdf_onepager()
    if pdf_bytes:
        st.download_button(
            "⬇️ PDF one-pager", data=pdf_bytes, file_name="re_sector_one_pager.pdf",
            mime="application/pdf", width="stretch",
        )
    else:
        st.caption("Install `fpdf2` to enable the PDF one-pager export (`pip install fpdf2`).")

    st.markdown("---")
    with st.expander("🤖 Ask the AI Analyst", expanded=False):
        st.caption(
            "Contextual Q&A grounded in everything on this dashboard -- "
            "e.g. *\"Why is Suzlon scoring lower on sentiment despite a strong print?\"*"
        )
        try:
            api_key = st.secrets.get("ANTHROPIC_API_KEY", "")
        except Exception:
            # st.secrets raises StreamlitSecretNotFoundError (not just an empty
            # dict) when no secrets.toml exists anywhere -- perfectly normal
            # for a fresh local checkout, so fall through to the env var / manual input.
            api_key = ""
        if not api_key:
            api_key = os.environ.get("ANTHROPIC_API_KEY", "")
        if not api_key:
            api_key = st.text_input("Anthropic API key", type="password",
                                     help="Not stored -- used only for this session's chat calls.")

        user_q = st.text_area("Your question", height=80, key="ai_q")
        if st.button("Ask", width="stretch"):
            if not api_key:
                st.warning("Add an Anthropic API key above (or set ANTHROPIC_API_KEY / "
                           "st.secrets) to use the AI analyst.")
            elif not user_q.strip():
                st.warning("Type a question first.")
            else:
                try:
                    import anthropic
                    client = anthropic.Anthropic(api_key=api_key)
                    context = build_ai_context()
                    with st.spinner("Thinking..."):
                        resp = client.messages.create(
                            model="claude-sonnet-5",
                            max_tokens=700,
                            system=(
                                "You are a sector research analyst assistant embedded in a live "
                                "Indian renewable-energy dashboard. Answer ONLY using the context "
                                "provided (scores, rationale, financials, news). If asked about "
                                "something not covered in the context, say so plainly rather than "
                                "guessing. Be concise and specific, citing company names and "
                                "numbers from the context where relevant."
                            ),
                            messages=[{"role": "user", "content": f"CONTEXT:\n{context}\n\nQUESTION: {user_q}"}],
                        )
                        answer = "".join(
                            block.text for block in resp.content if getattr(block, "type", "") == "text"
                        )
                    st.session_state.chat_history.append((user_q, answer))
                except ImportError:
                    st.error("Install the `anthropic` package first: `pip install anthropic`.")
                except Exception as e:
                    st.error(f"AI analyst call failed: {e}")

        for q, a in reversed(st.session_state.chat_history[-5:]):
            st.markdown(f"**Q:** {q}")
            st.markdown(f"{a}")
            st.markdown("---")


# =============================================================================
# TOP SECTION -- always visible: overall score, final call, drivers/risks
# =============================================================================

st.title("⚡ Indian Renewable Energy -- Sector Intelligence Dashboard")
st.caption(cfg.TOP_LEVEL["sector_name"])

top_col1, top_col2, top_col3 = st.columns([1, 2, 1])

with top_col1:
    score = cfg.TOP_LEVEL["overall_score"]
    color = sc.color_for(score)
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        number={"font": {"color": color, "size": 40}},
        gauge={
            "axis": {"range": [-3, 2], "tickvals": [-3, -2, -1, 0, 1, 2], "tickcolor": "#a79f8c"},
            "bar": {"color": color},
            "bgcolor": "#101f36",
            "borderwidth": 0,
            "steps": [
                {"range": [-3, -1], "color": "#0d1c30"},
                {"range": [-1, 1], "color": "#14293f"},
                {"range": [1, 2], "color": "#17301f"},
            ],
        },
        title={"text": f"Sector Score -- {sc.label_for(score)}", "font": {"size": 14, "color": "#ddc385"}},
    ))
    fig.update_layout(height=220, margin=dict(l=20, r=20, t=50, b=10),
                       paper_bgcolor="rgba(0,0,0,0)", font_color="#ece6d6")
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})

with top_col2:
    call = cfg.TOP_LEVEL["final_call"]
    st.markdown(
        f"""<div class="final-call-box" style="--call-color:{color};">
        <div style="font-size:0.85rem;color:var(--ac-text-dim);letter-spacing:0.05em;">FINAL CALL</div>
        <div style="font-size:1.7rem;font-weight:700;color:{color};">{call.upper()}</div>
        <div style="margin:4px 0 10px 0;color:var(--ac-text-dim);">Conviction: <b>{cfg.TOP_LEVEL['conviction']}</b></div>
        <div style="font-size:0.92rem;color:var(--ac-text);">{cfg.TOP_LEVEL['call_rationale']}</div>
        </div>""",
        unsafe_allow_html=True,
    )

with top_col3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown("**Last updated**")
    st.markdown(f"🕒 {st.session_state.last_refreshed}")
    st.markdown(f"**View horizon:** {horizon}")
    if st.button("🔄 Refresh All Data", width="stretch", type="primary"):
        with st.spinner("Refreshing... clearing cache and re-fetching live prices where available"):
            load_companies_df.clear()
            try_fetch_price_history.clear()
            progress = st.progress(0, text="Refreshing tickers...")
            tickers = [c.get("ticker") for c in cfg.COMPANIES if c.get("ticker")]
            for i, t in enumerate(tickers):
                try_fetch_price_history(t)
                progress.progress((i + 1) / max(len(tickers), 1), text=f"Refreshed {t}")
            st.session_state.last_refreshed = datetime.now().strftime("%d %b %Y, %H:%M")
        st.success("Refreshed live price data. Qualitative scores/news reflect the last deep-"
                   "research pass -- re-run research (see README) to update those.")
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

d_col, r_col = st.columns(2)
with d_col:
    st.markdown("##### 📈 Key Drivers")
    for d in cfg.TOP_LEVEL["key_drivers"]:
        st.markdown(f"- {d}")
with r_col:
    st.markdown("##### ⚠️ Key Risks")
    for r in cfg.TOP_LEVEL["key_risks"]:
        st.markdown(f"- {r}")

with st.expander("🔁 What would change this call?"):
    for w in cfg.TOP_LEVEL["what_would_change_the_call"]:
        st.markdown(f"- {w}")

st.markdown("---")

# =============================================================================
# APPLY SIDEBAR FILTERS to a working copy of the companies dataframe
# =============================================================================

companies_df = load_companies_df().copy()
companies_df["Type"] = companies_df["layer_id"].apply(company_type)

filtered_df = companies_df[
    companies_df["layer_id"].isin(selected_layers)
    & companies_df["Overall"].ge(min_score)
    & companies_df["Type"].isin(selected_types)
]

# =============================================================================
# TABS
# =============================================================================

tab_vc, tab_grid, tab_val, tab_macro, tab_risk, tab_news, tab_sources = st.tabs([
    "🗺️ Value Chain Map & Health",
    "🏢 Company Intelligence Grid",
    "💰 Valuation & Ownership",
    "🏛️ Macro + Policy Dashboard",
    "🌐 Risk Factors",
    "📰 News, Research & Concall Feed",
    "🔗 Data Sources & Transparency",
])

# ------------------------------------------------------------------ TAB 1 ---
with tab_vc:
    st.markdown("#### Value Chain Map & Health")
    st.caption(
        "Upstream/Manufacturing → Midstream/EPC & Components → Downstream/IPPs & Utilities → "
        "Enablers/Policy & Financing. Layer scores are a plain average of their constituent "
        "companies below (not hand-picked) -- see the Methodology note in Data Sources."
    )

    for layer in cfg.VALUE_CHAIN_LAYERS:
        layer_companies = filtered_df[filtered_df["layer_id"] == layer["id"]]
        if layer_companies.empty:
            continue
        avg = sc.aggregate(layer_companies["Overall"].tolist())
        color = sc.color_for(avg)

        st.markdown(
            f"""<div class="layer-card" style="border-left:5px solid {color};">
            <div style="display:flex;justify-content:space-between;align-items:baseline;">
                <div style="font-size:1.15rem;font-weight:700;color:var(--ac-gold-soft);">{layer['name']}</div>
                <div style="font-size:1.05rem;font-weight:700;color:{color};">
                    {avg:+.1f} · {sc.label_for(avg)}
                </div>
            </div>
            <div class="small-muted" style="margin:6px 0 10px 0;">{layer['description']}</div>
            """,
            unsafe_allow_html=True,
        )

        chip_html = ""
        for _, row in layer_companies.sort_values("Overall", ascending=False).iterrows():
            c_color = sc.color_for(row["Overall"])
            chip_html += (
                f'<span class="chip" style="border-color:{c_color}66;">'
                f'{row["Company"]} <b style="color:{c_color};">{row["Overall"]:+d}</b></span>'
            )
        st.markdown(chip_html + "</div>", unsafe_allow_html=True)

        with st.expander(f"Drill down: {layer['name']} companies"):
            for _, row in layer_companies.sort_values("Overall", ascending=False).iterrows():
                cbtn_col1, cbtn_col2 = st.columns([4, 1])
                with cbtn_col1:
                    st.markdown(
                        f"**{row['Company']}** ({row['Ticker']}) &nbsp; "
                        + sc.score_badge_markdown(row["Overall"]),
                        unsafe_allow_html=True,
                    )
                    st.caption(row["Actionable Insight"])
                with cbtn_col2:
                    if st.button("View details ▸", key=f"vc_btn_{row['id']}"):
                        st.session_state.selected_company = row["id"]

# ------------------------------------------------------------------ TAB 2 ---
with tab_grid:
    st.markdown("#### Company Intelligence Grid")
    search_col, sort_col = st.columns([2, 1])
    with search_col:
        search_text = st.text_input("Search company or ticker", "")
    with sort_col:
        sort_choice = st.selectbox(
            "Sort by", ["Overall Score (High→Low)", "Overall Score (Low→High)",
                        "Market Cap (High→Low)", "Name (A→Z)"],
        )

    grid_df = filtered_df.copy()
    if search_text.strip():
        mask = (
            grid_df["Company"].str.contains(search_text, case=False, na=False)
            | grid_df["Ticker"].str.contains(search_text, case=False, na=False)
        )
        grid_df = grid_df[mask]

    if sort_choice == "Overall Score (High→Low)":
        grid_df = grid_df.sort_values("Overall", ascending=False)
    elif sort_choice == "Overall Score (Low→High)":
        grid_df = grid_df.sort_values("Overall", ascending=True)
    elif sort_choice == "Market Cap (High→Low)":
        grid_df = grid_df.sort_values("Market Cap (₹cr)", ascending=False, na_position="last")
    else:
        grid_df = grid_df.sort_values("Company")

    display_cols = ["Company", "Ticker", "Layer", "Type", "Market Cap (₹cr)",
                     "Fundamentals", "Sentiment", "Overall", "Data Confidence"]
    styled = grid_df[display_cols].style.map(
        lambda v: f"background-color:{sc.color_for(v)}33;color:{sc.color_for(v)};font-weight:700;"
        if isinstance(v, (int, float)) and not pd.isna(v) else "",
        subset=["Fundamentals", "Sentiment", "Overall"],
    ).format({"Market Cap (₹cr)": lambda v: f"{v:,.0f}" if pd.notna(v) else "—"})

    st.dataframe(styled, width="stretch", height=420, hide_index=True)
    st.caption(
        "Fundamentals / Sentiment / Overall use the -3..+2 scale "
        "(Strongly Bearish → Bullish). 'Data Confidence' flags rows where this research "
        "pass could not independently verify a full quarterly filing (see Data Sources tab)."
    )

    st.markdown("##### 🔎 Company Detail View")
    name_to_id = dict(zip(grid_df["Company"], grid_df["id"]))
    if name_to_id:
        default_name = None
        if st.session_state.selected_company:
            default_name = next((n for n, i in name_to_id.items()
                                  if i == st.session_state.selected_company), None)
        chosen_name = st.selectbox(
            "Select a company", options=list(name_to_id.keys()),
            index=(list(name_to_id.keys()).index(default_name) if default_name in name_to_id else 0),
        )
        chosen_id = name_to_id[chosen_name]
        company = next(c for c in cfg.COMPANIES if c["id"] == chosen_id)
        st.session_state.selected_company = chosen_id

        detail_col1, detail_col2 = st.columns([2, 1])
        with detail_col1:
            st.markdown(f"### {company['name']}")
            st.markdown(
                sc.score_badge_markdown(company["overall_score"]) + "&nbsp;&nbsp;" +
                f'<span class="small-muted">Fundamentals {company["fundamentals_score"]:+d} · '
                f'Sentiment {company["sentiment_score"]:+d}</span>',
                unsafe_allow_html=True,
            )
            st.markdown(f"*{company['score_rationale']}*")

            fs = company["financial_snapshot"]
            m1, m2, m3 = st.columns(3)
            m1.metric("Revenue (₹cr)", fs.get("revenue_cr") or "—", fs.get("revenue_yoy") or "")
            m2.metric("EBITDA (₹cr)", fs.get("ebitda_cr") or "—", fs.get("ebitda_yoy") or "")
            m3.metric("PAT (₹cr)", fs.get("pat_cr") or "—", fs.get("pat_yoy") or "")
            st.caption(fs.get("period", ""))

            st.markdown("**Order Book / Guidance**")
            st.write(company["order_book_guidance"])
            st.markdown("**Analyst Consensus**")
            st.write(company["analyst_consensus"])
            st.markdown("**Actionable Insight**")
            st.write(company["actionable_insight"])

            if company.get("data_confidence") == "low":
                st.markdown(
                    '<span class="data-gap">⚠ DATA GAP: not independently verified this research '
                    "pass -- refresh before citing hard numbers.</span>",
                    unsafe_allow_html=True,
                )

            st.markdown("**Recent News (scored)**")
            if company["recent_news"]:
                for n in company["recent_news"]:
                    st.markdown(
                        f"{sc.score_badge_markdown(n['score'], show_value=False)} "
                        f"**{n['title']}** — *{n['source']}, {n['date']}*  \n"
                        f"[source]({n['url']})",
                        unsafe_allow_html=True,
                    )
            else:
                st.caption("No scored news items captured for this name in the current research pass.")

            st.markdown(f"[🔗 Investor Relations page]({company['ir_link']})")

        with detail_col2:
            st.markdown("**Price (3-month, live if available)**")
            hist = try_fetch_price_history(company.get("ticker"))
            if hist is not None and len(hist) > 1:
                spark_fig = go.Figure(go.Scatter(y=hist.values, mode="lines",
                                                  line=dict(color=sc.color_for(company["overall_score"]), width=2)))
                spark_fig.update_layout(height=180, margin=dict(l=10, r=10, t=10, b=10),
                                         paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                                         xaxis_visible=False, yaxis_visible=False)
                st.plotly_chart(spark_fig, width="stretch", config={"displayModeBar": False})
            else:
                st.info(
                    "Live price chart unavailable (no network access, `yfinance` not installed, "
                    "or ticker didn't resolve). Install `yfinance` and click **Refresh All Data**, "
                    "or wire in another price API -- see README."
                )
    else:
        st.info("No companies match the current filters.")

# ------------------------------------------------------------------ TAB 3 ---
with tab_val:
    st.markdown("#### Valuation & Ownership")
    st.info(mkt.VALUATION_FRAMEWORK["coverage_note"], icon="ℹ️")

    st.markdown("##### Sector Valuation Benchmarks")
    for b in mkt.VALUATION_FRAMEWORK["sector_benchmarks"]:
        st.markdown(
            f"""<div class="metric-card" style="margin-bottom:12px;">
            <div style="font-weight:700;color:var(--ac-gold-soft);">{b['metric']}</div>
            <div style="font-size:1.05rem;margin:4px 0;">{b['value']}</div>
            <div class="small-muted">{b['note']}</div>
            <div style="margin-top:6px;"><a class="source-link" href="{b['url']}" target="_blank">
                {b['source']} ({b['date']})</a></div>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown("##### Verified Company Snapshots")
    st.caption("Only names where this research pass could independently confirm valuation or "
               "ownership figures. Absence from this list is a data gap, not a clean bill of health.")
    id_to_name = {c["id"]: c["name"] for c in cfg.COMPANIES}
    for s in mkt.VALUATION_FRAMEWORK["company_snapshots"]:
        cname = id_to_name.get(s["company_id"], s["company_id"])
        metrics_line = []
        if s.get("pe") is not None:
            metrics_line.append(f"P/E {s['pe']}x")
        if s.get("pb") is not None:
            metrics_line.append(f"P/B {s['pb']}x")
        if s.get("net_debt_to_ebitda") is not None:
            metrics_line.append(f"Net Debt/EBITDA {s['net_debt_to_ebitda']}x")
        if s.get("promoter_pct") is not None:
            metrics_line.append(f"Promoter {s['promoter_pct']}%")
        if s.get("fii_pct") is not None:
            metrics_line.append(f"FII {s['fii_pct']}%")
        if s.get("dii_pct") is not None:
            metrics_line.append(f"DII {s['dii_pct']}%")
        st.markdown(
            f"""<div class="metric-card" style="margin-bottom:12px;">
            <div style="font-weight:700;color:var(--ac-gold-soft);">{cname}
                <span class="small-muted">(as of {s['as_of']})</span></div>
            <div style="margin:6px 0;">{' &nbsp;·&nbsp; '.join(metrics_line)}</div>
            <div class="small-muted">{s['trend_note']}</div>
            <div style="margin-top:6px;"><a class="source-link" href="{s['url']}" target="_blank">
                {s['source']}</a></div>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown("##### Sector-Wide Ownership Pattern")
    st.write(mkt.VALUATION_FRAMEWORK["sector_wide_ownership_note"])

# ------------------------------------------------------------------ TAB 4 ---
with tab_macro:
    st.markdown("#### Macro + Policy Dashboard")
    st.caption("Each metric carries its own 6-level score and a direct source link.")

    cols = st.columns(3)
    for i, m in enumerate(cfg.MACRO_INDICATORS):
        with cols[i % 3]:
            color = sc.color_for(m["score"])
            st.markdown(
                f"""<div class="metric-card" style="border-top:3px solid {color};margin-bottom:14px;">
                <div style="font-weight:700;color:var(--ac-gold-soft);">{m['metric']}</div>
                <div style="font-size:1.1rem;color:{color};font-weight:700;margin:4px 0;">{m['value']}</div>
                <div style="margin-bottom:6px;">{sc.score_badge_markdown(m['score'])}</div>
                <div class="small-muted">{m['rationale']}</div>
                <div style="margin-top:6px;"><a class="source-link" href="{m['url']}" target="_blank">
                    {m['source']}</a></div>
                </div>""",
                unsafe_allow_html=True,
            )

# ------------------------------------------------------------------ TAB 5 ---
with tab_risk:
    st.markdown("#### Risk Factors: Currency, Input Costs & Competitive Landscape")
    st.caption(
        "Cross-cutting sensitivities that can move the whole board at once, rather than "
        "judgments about any single company's execution."
    )

    for key in ("currency_and_rates", "input_costs", "competitive_landscape"):
        block = mkt.RISK_FACTORS[key]
        st.markdown(f"##### {block['title']}")
        st.markdown(
            f'<span class="chip">Net read: {block["read"]}</span> '
            f'<span class="small-muted">as of {block["as_of"]}</span>',
            unsafe_allow_html=True,
        )
        dp_cols = st.columns(len(block["data_points"]))
        for col, dp in zip(dp_cols, block["data_points"]):
            with col:
                link = f'<a class="source-link" href="{dp["url"]}" target="_blank">{dp["source"]}</a>' \
                       if dp.get("url") else f'<span class="small-muted">{dp["source"]}</span>'
                st.markdown(
                    f"""<div class="metric-card" style="margin-bottom:12px;">
                    <div style="font-weight:700;color:var(--ac-gold-soft);font-size:0.88rem;">{dp['label']}</div>
                    <div style="margin:4px 0;font-size:0.92rem;">{dp['value']}</div>
                    <div style="margin-top:6px;">{link}</div>
                    </div>""",
                    unsafe_allow_html=True,
                )
        st.markdown(f'<div class="small-muted">{block["sector_impact"]}</div>', unsafe_allow_html=True)
        st.markdown('<hr class="gold-rule">', unsafe_allow_html=True)

    gcs = mkt.RISK_FACTORS["competitive_landscape"]["governance_case_study"]
    st.markdown("##### Governance Watch-Out")
    st.warning(f"**{gcs['company']}**\n\n{gcs['summary']}", icon="⚠️")
    st.markdown(f'<a class="source-link" href="{gcs["url"]}" target="_blank">{gcs["source"]}</a>',
                unsafe_allow_html=True)

# ------------------------------------------------------------------ TAB 6 ---
with tab_news:
    st.markdown("#### News, Research & Concall Feed")
    news_min_score = st.slider("Minimum score to show", -3, 2, -3, key="news_min_score")
    news_search = st.text_input("Filter by keyword", "", key="news_search")

    news_items = [n for n in cfg.NEWS_FEED if n["score"] >= news_min_score]
    if news_search.strip():
        kw = news_search.lower()
        news_items = [n for n in news_items if kw in n["title"].lower() or kw in n["excerpt"].lower()]

    if horizon.startswith("Short-term"):
        st.caption("Short-term view: showing the most recent items first (last ~90 days weighted heavier).")
    news_items = sorted(news_items, key=lambda n: n["date"], reverse=True)

    if not news_items:
        st.info("No news items match the current filters.")
    for n in news_items:
        with st.container():
            st.markdown(
                f"""<div class="metric-card" style="margin-bottom:10px;">
                <div style="display:flex;justify-content:space-between;">
                    <div style="font-weight:700;color:var(--ac-gold-soft);">{n['title']}</div>
                    {sc.score_badge_markdown(n['score'])}
                </div>
                <div class="small-muted">{n['source']} · {n['date']}</div>
                <div style="margin:6px 0;">{n['excerpt']}</div>
                <a class="source-link" href="{n['url']}" target="_blank">Read original ↗</a>
                </div>""",
                unsafe_allow_html=True,
            )

# ------------------------------------------------------------------ TAB 5 ---
with tab_sources:
    st.markdown("#### Data Sources & Transparency")
    st.caption("Every source category used to build this dashboard, with last-fetched status.")

    for category, items in cfg.DATA_SOURCES.items():
        st.markdown(f"##### {category}")
        src_df = pd.DataFrame(items)
        st.dataframe(src_df, width="stretch", hide_index=True)

    st.markdown("---")
    st.markdown("#### Methodology")
    st.markdown(cfg.METHODOLOGY_NOTE)

st.markdown("---")
st.caption(
    "⚠️ This dashboard is a research aid, not investment advice. Company fundamentals move every "
    "quarter -- verify current figures via each company's investor-relations page (linked in the "
    "Company Intelligence Grid) before making any capital-allocation decision. Data as of the last "
    f"deep-research pass: {cfg.TOP_LEVEL['last_deep_research']}."
)

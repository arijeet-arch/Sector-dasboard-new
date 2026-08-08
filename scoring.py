"""
scoring.py
----------
Central scoring engine for the Sector Intelligence Dashboard.

Implements the MANDATORY 6-level scoring scale used everywhere in this app,
plus small helper functions for labels, colors, and aggregation so that every
tab (Value Chain, Company Grid, Macro, News) speaks the same scoring language.

This file has NO Streamlit dependency on purpose -> it can be unit-tested or
reused by a batch/notebook re-scoring job independently of the UI.
"""

from __future__ import annotations
from statistics import mean
from typing import Iterable, Optional

# ---------------------------------------------------------------------------
# The 6-level scale (exact numeric values used for all aggregation)
# ---------------------------------------------------------------------------
SCORE_LABELS = {
    -3: "Strongly Bearish",
    -2: "Bearish",
    -1: "Mildly Bearish",
     0: "Neutral",
     1: "Mildly Bullish",
     2: "Bullish",
}

SCORE_SHORT = {
    -3: "STRONG SELL",
    -2: "BEARISH",
    -1: "MILD BEARISH",
     0: "NEUTRAL",
     1: "MILD BULLISH",
     2: "BULLISH",
}

# Hex colors tuned for a dark finance theme (loaded by app.py's CSS too)
SCORE_COLORS = {
    -3: "#ef4444",  # red-500
    -2: "#f87171",  # red-400
    -1: "#fb923c",  # orange-400 (amber leaning)
     0: "#94a3b8",  # slate-400 (neutral gray-blue)
     1: "#4ade80",  # green-400
     2: "#22c55e",  # green-500 (stronger)
}

FINAL_CALL_OPTIONS = [
    "Go Long",
    "Accumulate",
    "Hold",
    "Reduce",
    "Book Profits",
    "Go Short",
]

CONVICTION_LEVELS = ["Low", "Medium", "Medium-High", "High"]


def clamp_score(value: float) -> int:
    """Clamp any numeric score to the nearest valid integer in [-3, 2]."""
    rounded = round(value)
    return max(-3, min(2, int(rounded)))


def label_for(score: float) -> str:
    return SCORE_LABELS[clamp_score(score)]


def short_label_for(score: float) -> str:
    return SCORE_SHORT[clamp_score(score)]


def color_for(score: float) -> str:
    return SCORE_COLORS[clamp_score(score)]


def aggregate(scores: Iterable[Optional[float]], weights: Optional[Iterable[float]] = None) -> float:
    """
    Aggregate a list of scores (ignoring None) into a single float score.
    If weights are supplied (same length, aligned to the non-None scores after
    filtering), a weighted average is used; otherwise a simple mean.
    Returns 0.0 (Neutral) if there is nothing to aggregate -> avoids crashes
    on empty layers/filters.
    """
    pairs = [(s, w) for s, w in zip(scores, weights or [1] * len(list(scores) if not hasattr(scores, "__len__") else scores)) if s is not None] if weights else None

    clean = [s for s in scores if s is not None]
    if not clean:
        return 0.0
    if weights is None:
        return mean(clean)

    # weighted path (weights aligned positionally to the original iterable)
    scores_list = list(scores)
    weights_list = list(weights)
    num, den = 0.0, 0.0
    for s, w in zip(scores_list, weights_list):
        if s is None:
            continue
        num += s * w
        den += w
    return num / den if den else 0.0


def blend_fundamental_sentiment(fundamentals_score: float, sentiment_score: float,
                                 fundamentals_weight: float = 0.6) -> int:
    """
    The dashboard's default company-level 'Overall Score' recipe:
    60% fundamentals + 40% sentiment/news, per the methodology note shown in
    the Data Sources & Transparency tab. Returns a clamped integer score.
    """
    blended = fundamentals_score * fundamentals_weight + sentiment_score * (1 - fundamentals_weight)
    return clamp_score(blended)


def score_badge_markdown(score: float, show_value: bool = True) -> str:
    """Small inline HTML badge used inside dataframes / cards."""
    c = color_for(score)
    lbl = short_label_for(score)
    val = f"{score:+d}" if float(score).is_integer() else f"{score:+.1f}"
    text = f"{val} · {lbl}" if show_value else lbl
    return (
        f'<span style="background:{c}22;color:{c};border:1px solid {c}66;'
        f'padding:2px 8px;border-radius:999px;font-size:0.78rem;font-weight:600;'
        f'white-space:nowrap;">{text}</span>'
    )


def conviction_from_dispersion(scores: Iterable[Optional[float]]) -> str:
    """
    Cheap heuristic: tight agreement across constituent scores -> higher
    conviction; wide disagreement -> lower conviction. Used to auto-suggest
    (not dictate) the conviction level shown in the top banner.
    """
    clean = [s for s in scores if s is not None]
    if len(clean) < 2:
        return "Medium"
    spread = max(clean) - min(clean)
    if spread <= 1:
        return "High"
    elif spread <= 2:
        return "Medium-High"
    elif spread <= 3:
        return "Medium"
    return "Low"

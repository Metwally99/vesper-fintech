"""Track C: Hybrid Signal Fusion Engine with Dynamic Shock Weighting & Divergence Guardrail."""
from typing import Any


DEFAULT_WEIGHT_TS = 0.60
DIVERGENCE_THRESHOLD = 0.25
SHOCK_ZSCORE_TRIGGER = 1.50
DIVERGENCE_DAMPENING = 0.45


def compute_dynamic_weights(
    news_shock_zscore: float = 0.0,
    base_weight_ts: float = DEFAULT_WEIGHT_TS,
) -> tuple[float, float, bool]:
    """Compute effective (weight_ts, weight_news, shock_active).

    Under normal headline volume, defaults to 60% Time-Series / 40% News NLP.
    When breaking high-volume news arrives (z-score >= 1.5), smoothly shifts
    up to +20% weight toward News NLP so fast-moving catalysts aren't drowned out.
    """
    shock = max(0.0, float(news_shock_zscore or 0.0))
    if shock >= SHOCK_ZSCORE_TRIGGER:
        shift = min(0.20, 0.08 * (shock - 1.0))
        w_ts = round(max(0.40, base_weight_ts - shift), 3)
        w_news = round(1.0 - w_ts, 3)
        return w_ts, w_news, True

    w_ts = round(max(0.20, min(0.80, base_weight_ts)), 3)
    return w_ts, round(1.0 - w_ts, 3), False


def fuse_signals(
    ts_score: float,
    news_score: float,
    *,
    news_shock_zscore: float = 0.0,
    weight_ts: float | None = None,
) -> dict[str, Any]:
    """Fuse Track A (S_ts in [-1, 1]) and Track B (S_news in [-1, 1]) with Divergence Guardrail."""
    s_ts = max(-1.0, min(1.0, float(ts_score)))
    s_news = max(-1.0, min(1.0, float(news_score)))
    shock = round(float(news_shock_zscore or 0.0), 3)

    dyn_ts, dyn_news, shock_active = compute_dynamic_weights(shock)
    if weight_ts is None:
        w_ts, w_news = dyn_ts, dyn_news
    else:
        w_ts = round(max(0.20, min(0.80, float(weight_ts))), 3)
        w_news = round(1.0 - w_ts, 3)

    conflict = (
        (s_ts > DIVERGENCE_THRESHOLD and s_news < -DIVERGENCE_THRESHOLD)
        or (s_ts < -DIVERGENCE_THRESHOLD and s_news > DIVERGENCE_THRESHOLD)
    )

    raw = w_ts * s_ts + w_news * s_news
    if conflict:
        raw *= DIVERGENCE_DAMPENING

    final_score = round(max(-1.0, min(1.0, raw)), 3)
    conviction = max(12, min(96, int(round(50 + final_score * 44))))

    if conflict:
        verdict = "DIVERGENT"
    elif conviction >= 64:
        verdict = "CONSTRUCTIVE"
    elif conviction <= 40:
        verdict = "CAUTIOUS"
    else:
        verdict = "NEUTRAL"

    return {
        "final_score": final_score,
        "conviction": conviction,
        "verdict": verdict,
        "conflict": conflict,
        "weight_ts": w_ts,
        "weight_news": w_news,
        "default_weight_ts": dyn_ts,
        "default_weight_news": dyn_news,
        "news_shock_zscore": shock,
        "shock_active": shock_active,
    }

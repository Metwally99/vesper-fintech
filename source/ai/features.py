"""Leakage-free financial time-series feature engineering (strictly causal: all features at row t use data <= t)."""
import numpy as np
import pandas as pd

FEATURE_COLUMNS: list[str] = [
    "ret_1d",
    "ret_3d",
    "ret_5d",
    "ret_10d",
    "ret_20d",
    "vol_5d",
    "vol_20d",
    "rsi_14",
    "macd_diff",
    "bb_zscore",
    "vol_ratio_20d",
    "hl_spread",
]


def build_causal_features(df: pd.DataFrame) -> pd.DataFrame:
    """Given daily OHLCV DataFrame sorted ascending by `ts`, compute strictly causal technical features.
    Target columns are constructed separately via `.shift(-horizon)` ONLY for rows where target is observed.
    """
    out = df.sort_values("ts").reset_index(drop=True).copy()
    close = out["close"].astype(float)
    volume = out["volume"].astype(float).replace(0.0, np.nan).ffill().fillna(1.0)
    high = out["high"].astype(float)
    low = out["low"].astype(float)

    log_c = np.log(close.clip(lower=1e-6))
    out["ret_1d"] = log_c.diff(1)
    out["ret_3d"] = log_c.diff(3)
    out["ret_5d"] = log_c.diff(5)
    out["ret_10d"] = log_c.diff(10)
    out["ret_20d"] = log_c.diff(20)

    out["vol_5d"] = out["ret_1d"].rolling(5, min_periods=5).std()
    out["vol_20d"] = out["ret_1d"].rolling(20, min_periods=20).std()

    # Causal RSI(14)
    delta = close.diff(1)
    gain = delta.clip(lower=0.0).rolling(14, min_periods=14).mean()
    loss = (-delta.clip(upper=0.0)).rolling(14, min_periods=14).mean()
    rs = gain / loss.replace(0.0, 1e-9)
    out["rsi_14"] = (100.0 - (100.0 / (1.0 + rs))) / 100.0

    # Causal MACD histogram (normalized by price)
    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()
    macd = ema12 - ema26
    signal = macd.ewm(span=9, adjust=False).mean()
    out["macd_diff"] = (macd - signal) / close.clip(lower=1e-6)

    # Causal Bollinger z-score(20)
    ma20 = close.rolling(20, min_periods=20).mean()
    sd20 = close.rolling(20, min_periods=20).std().replace(0.0, 1e-6)
    out["bb_zscore"] = (close - ma20) / sd20

    # Volume ratio & intraday range
    vol_ma20 = volume.rolling(20, min_periods=20).mean().replace(0.0, 1.0)
    out["vol_ratio_20d"] = np.log((volume / vol_ma20).clip(lower=0.05, upper=20.0))
    out["hl_spread"] = (high - low) / close.clip(lower=1e-6)

    return out


def make_supervised_dataset(feat_df: pd.DataFrame, horizon_days: int) -> tuple[pd.DataFrame, pd.Series, pd.DataFrame]:
    """Build (X_train_all, y_forward_log_return, X_latest_row) without target leakage.
    Every row i in X_train_all uses features <= i and predicts log(close[i + h] / close[i]).
    """
    log_c = np.log(feat_df["close"].astype(float).clip(lower=1e-6))
    target = log_c.shift(-horizon_days) - log_c

    valid_feat = feat_df[FEATURE_COLUMNS].replace([np.inf, -np.inf], np.nan)
    latest_row = valid_feat.dropna().iloc[[-1]].copy()

    train_mask = valid_feat.notna().all(axis=1) & target.notna()
    X = valid_feat.loc[train_mask].copy()
    y = target.loc[train_mask].copy()
    return X, y, latest_row

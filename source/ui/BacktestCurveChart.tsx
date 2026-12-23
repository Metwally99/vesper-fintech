"use client";

import { useEffect, useRef } from "react";
import { ColorType, createChart, LineStyle, UTCTimestamp } from "lightweight-charts";

interface CurvePoint {
  time: number;
  fused: number;
  ml_only: number;
  buy_hold: number;
}

export function BacktestCurveChart({
  data,
  height = 185,
}: {
  data: CurvePoint[];
  height?: number;
}) {
  const containerRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    const el = containerRef.current;
    if (!el || !data.length) return;

    const chart = createChart(el, {
      height,
      layout: {
        background: { type: ColorType.Solid, color: "transparent" },
        textColor: "#78716C",
        fontFamily: "ui-monospace, SFMono-Regular, Menlo, monospace",
        fontSize: 11,
      },
      grid: {
        vertLines: { color: "rgba(255,250,245,0.035)" },
        horzLines: { color: "rgba(255,250,245,0.05)" },
      },
      rightPriceScale: {
        borderColor: "rgba(255,250,245,0.08)",
      },
      timeScale: {
        borderColor: "rgba(255,250,245,0.08)",
        timeVisible: false,
      },
      crosshair: {
        vertLine: { color: "rgba(255,250,245,0.20)", style: LineStyle.Dashed },
        horzLine: { color: "rgba(255,250,245,0.14)", style: LineStyle.Dashed },
      },
    });

    // Deduplicate ascending timestamps for lightweight-charts safety
    const seen = new Set<number>();
    const clean = data
      .filter((pt) => {
        if (seen.has(pt.time)) return false;
        seen.add(pt.time);
        return true;
      })
      .sort((a, b) => a.time - b.time);

    const buyHoldSeries = chart.addLineSeries({
      color: "rgba(168, 162, 158, 0.55)",
      lineWidth: 1,
      lineStyle: LineStyle.Dashed,
      priceLineVisible: false,
      lastValueVisible: false,
    });
    buyHoldSeries.setData(clean.map((p) => ({ time: p.time as UTCTimestamp, value: p.buy_hold })));

    const mlSeries = chart.addLineSeries({
      color: "rgba(52, 211, 153, 0.85)",
      lineWidth: 2,
      priceLineVisible: false,
      lastValueVisible: false,
    });
    mlSeries.setData(clean.map((p) => ({ time: p.time as UTCTimestamp, value: p.ml_only })));

    const fusedSeries = chart.addLineSeries({
      color: "#9FA8FF",
      lineWidth: 2,
      priceLineVisible: false,
    });
    fusedSeries.setData(clean.map((p) => ({ time: p.time as UTCTimestamp, value: p.fused })));

    chart.timeScale().fitContent();

    const ro = new ResizeObserver(() => {
      if (el.clientWidth > 0) chart.applyOptions({ width: el.clientWidth });
    });
    ro.observe(el);

    return () => {
      ro.disconnect();
      chart.remove();
    };
  }, [data, height]);

  return (
    <div>
      <div ref={containerRef} className="w-full" style={{ height }} />
      <div className="mt-2 flex flex-wrap gap-4 text-[11px] font-mono text-[#78716C]">
        <span className="text-[#9FA8FF]">— AI-Fused + Guardrail</span>
        <span className="text-[#34D399]">— LightGBM + HW ML Only</span>
        <span className="text-[#A8A29E]">- - Passive Buy &amp; Hold ($10k base)</span>
      </div>
    </div>
  );
}

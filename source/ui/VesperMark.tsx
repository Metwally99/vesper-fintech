"use client";

export function VesperMark({
  className = "w-5 h-5",
  animated = false,
}: {
  className?: string;
  animated?: boolean;
}) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 32 32"
      fill="none"
      aria-hidden="true"
      className={className}
    >
      <path
        d="M5.5 7.5L15.15 25.4C15.52 26.08 16.48 26.08 16.85 25.4L26.5 7.5"
        stroke="#FAF8F5"
        strokeWidth="2.5"
        strokeLinecap="round"
        strokeLinejoin="round"
        className={animated ? "vesper-mark-outer" : undefined}
      />
      <path
        d="M11.6 7.5L16 15.8L20.4 7.5"
        stroke="#FAF8F5"
        strokeOpacity="0.42"
        strokeWidth="1.8"
        strokeLinecap="round"
        strokeLinejoin="round"
        className={animated ? "vesper-mark-inner" : "transition-opacity duration-200 group-hover:opacity-90"}
      />
    </svg>
  );
}

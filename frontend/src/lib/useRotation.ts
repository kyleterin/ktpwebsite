import { useEffect, useState } from "react";

// Cycles 0..count-1 every `intervalMs`. Stays on the first item for visitors who
// prefer reduced motion.
export function useRotation(count: number, intervalMs: number): number {
  const [index, setIndex] = useState(0);

  useEffect(() => {
    if (count < 2) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const id = setInterval(() => setIndex((i) => (i + 1) % count), intervalMs);
    return () => clearInterval(id);
  }, [count, intervalMs]);

  return index;
}

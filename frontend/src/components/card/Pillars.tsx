import Reveal from "./Reveal";
import { PILLARS } from "@/lib/cardData";

// Three lean rows rather than cards: the earlier services strip was cut for being
// too maximalist, so this stays typographic and quiet.
export default function Pillars() {
  return (
    <section data-testid="pillars-section" className="mt-16 sm:mt-24">
      <Reveal>
        <p className="font-mono text-xs uppercase tracking-[0.3em] text-zinc-500">What I do</p>
        <h2 className="mt-2 font-heading text-2xl font-bold uppercase tracking-tight text-white sm:text-3xl">
          Three lanes, one{" "}
          <span className="font-serif normal-case italic tracking-normal text-amber-400/90">call</span>
        </h2>
      </Reveal>
      <div className="mt-8 border-b border-white/8">
        {PILLARS.map((p, i) => (
          <Reveal key={p.key} delay={i * 0.08}>
            <div
              data-testid={`pillar-${p.key}`}
              className="grid grid-cols-[2.5rem_1fr] gap-x-4 border-t border-white/8 py-6 sm:grid-cols-[3.5rem_1fr] sm:py-8"
            >
              <span className="pt-1 font-mono text-xs tracking-[0.2em] text-amber-500/80">
                {String(i + 1).padStart(2, "0")}
              </span>
              <div className="min-w-0">
                <h3 className="font-heading text-lg font-bold uppercase tracking-tight text-white sm:text-xl">
                  {p.title}
                </h3>
                <p className="mt-2 max-w-2xl text-sm leading-relaxed text-zinc-400 sm:text-base">{p.line}</p>
                <p className="mt-3 font-mono text-[10px] uppercase leading-relaxed tracking-[0.18em] text-zinc-500">
                  {p.credits.join("  ·  ")}
                </p>
              </div>
            </div>
          </Reveal>
        ))}
      </div>
    </section>
  );
}

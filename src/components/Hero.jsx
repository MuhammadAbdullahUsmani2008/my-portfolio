import { m, useMotionTemplate, useMotionValue, useSpring } from "framer-motion";
import { ArrowDown, ArrowUpRight, Download } from "lucide-react";
import { marquee, personalInfo, roles } from "../data/portfolioData";
import { GithubIcon, LinkedinIcon, Magnetic, RotatingWords, Tilt, WordReveal, ease } from "./ui";

const rise = (delay) => ({
  initial: { opacity: 0, y: 28 },
  animate: { opacity: 1, y: 0 },
  transition: { duration: 0.8, delay, ease },
});

const socialClass =
  "grid h-12 w-12 place-items-center rounded-full border border-line text-muted transition-colors hover:border-accent hover:text-accent";

export default function Hero() {
  // Glow that follows the cursor across the hero
  const mx = useMotionValue(-600);
  const my = useMotionValue(-600);
  const sx = useSpring(mx, { stiffness: 90, damping: 20 });
  const sy = useSpring(my, { stiffness: 90, damping: 20 });
  const glow = useMotionTemplate`radial-gradient(520px circle at ${sx}px ${sy}px, color-mix(in srgb, var(--color-accent) 14%, transparent), transparent 70%)`;

  const onMove = (e) => {
    if (e.pointerType !== "mouse") return;
    const r = e.currentTarget.getBoundingClientRect();
    mx.set(e.clientX - r.left);
    my.set(e.clientY - r.top);
  };

  return (
    <section id="top" onPointerMove={onMove} className="relative overflow-hidden pt-18">
      <div className="grid-bg pointer-events-none absolute inset-0" aria-hidden="true" />
      <div
        className="glow-blob pointer-events-none absolute -top-72 left-1/2 -ml-[600px] h-[820px] w-[1200px] lg:animate-drift"
        aria-hidden="true"
      />
      <m.div className="pointer-events-none absolute inset-0" style={{ background: glow }} aria-hidden="true" />

      <div className="relative mx-auto grid max-w-6xl items-center gap-12 px-5 pb-16 pt-14 md:px-8 md:pt-24 lg:grid-cols-[1.5fr_1fr] lg:gap-16 lg:pb-24">
        <div>
          <m.p
            {...rise(0)}
            className="inline-flex items-center gap-2.5 rounded-full border border-line bg-panel/70 px-4 py-2 font-mono text-xs text-muted"
          >
            <span className="relative flex h-2 w-2">
              <span className="absolute inset-0 animate-pulse-dot rounded-full bg-emerald-400" />
              <span className="relative h-2 w-2 rounded-full bg-emerald-400" />
            </span>
            Open to opportunities &amp; collaborations
          </m.p>

          <h1
            aria-label={personalInfo.name}
            className="mt-7 font-display text-[clamp(2.75rem,6.2vw,4.75rem)] font-semibold leading-[0.95] tracking-[-0.03em]"
          >
            <span aria-hidden="true">
              <WordReveal text="Muhammad" delay={0.1} />
              <br />
              <span className="whitespace-nowrap">
                <WordReveal text="Abdullah" delay={0.2} />{" "}
                <WordReveal text="Usmani" delay={0.3} wordClassName="text-gradient" />
              </span>
            </span>
          </h1>

          <m.p {...rise(0.45)} className="mt-6 font-mono text-sm uppercase tracking-[0.2em] text-accent">
            <RotatingWords words={roles} />
          </m.p>

          <m.p {...rise(0.55)} className="mt-4 max-w-xl text-lg leading-relaxed text-muted text-pretty">
            {personalInfo.tagline}
          </m.p>

          <m.div {...rise(0.65)} className="mt-9 flex flex-wrap items-center gap-3">
            <Magnetic>
              <a
                href="#work"
                className="group inline-flex items-center gap-2 rounded-full bg-accent px-6 py-3.5 font-medium text-ink shadow-lg shadow-accent/20 transition-shadow hover:shadow-accent/40"
              >
                View my work
                <ArrowDown size={17} className="transition-transform group-hover:translate-y-0.5" />
              </a>
            </Magnetic>
            <Magnetic>
              <a
                href={personalInfo.resume}
                download
                className="inline-flex items-center gap-2 rounded-full border border-line bg-panel px-6 py-3.5 font-medium transition-colors hover:border-accent hover:text-accent"
              >
                <Download size={17} />
                Download CV
              </a>
            </Magnetic>
            <div className="flex items-center gap-2 sm:ml-2">
              <Magnetic strength={0.4}>
                <a
                  href={personalInfo.github}
                  target="_blank"
                  rel="noreferrer"
                  aria-label="GitHub"
                  className={socialClass}
                >
                  <GithubIcon />
                </a>
              </Magnetic>
              <Magnetic strength={0.4}>
                <a
                  href={personalInfo.linkedin}
                  target="_blank"
                  rel="noreferrer"
                  aria-label="LinkedIn"
                  className={socialClass}
                >
                  <LinkedinIcon />
                </a>
              </Magnetic>
            </div>
          </m.div>
        </div>

        <m.div
          initial={{ scale: 0.96 }}
          animate={{ scale: 1 }}
          transition={{ duration: 1, ease }}
          className="relative mx-auto w-full max-w-[340px] lg:max-w-none"
        >
          <div className="lg:animate-float">
            <div
              className="photo-glow absolute -inset-16"
              aria-hidden="true"
            />
            <Tilt className="rounded-[1.75rem]">
              <div className="relative overflow-hidden rounded-[1.75rem] border border-line bg-panel">
                <img
                  src={personalInfo.avatar}
                  srcSet={personalInfo.avatarSet}
                  sizes="(min-width: 1024px) 420px, 340px"
                  alt={`Portrait of ${personalInfo.name}`}
                  width="800"
                  height="1067"
                  fetchPriority="high"
                  decoding="async"
                  className="aspect-[3/4] w-full object-cover object-top"
                />
                <div className="border-t border-line px-5 py-4">
                  <p className="font-mono text-[11px] uppercase tracking-[0.2em] text-accent">Currently</p>
                  <p className="mt-1 font-display text-lg font-medium leading-snug">
                    Testing &amp; debugging an AI-agent platform at ChatGrain
                  </p>
                </div>
              </div>
            </Tilt>
            <div className="absolute -right-2 -top-4 md:-right-5">
              <Magnetic strength={0.45}>
                <a
                  href="#contact"
                  className="grid h-20 w-20 place-items-center rounded-full bg-accent text-ink shadow-xl shadow-accent/20 transition-transform duration-300 hover:rotate-45"
                  aria-label="Get in touch"
                >
                  <ArrowUpRight size={30} strokeWidth={1.75} />
                </a>
              </Magnetic>
            </div>
          </div>
        </m.div>
      </div>

      <div className="group/marquee relative overflow-hidden border-y border-line bg-panel/50 py-5" aria-hidden="true">
        <div className="flex w-max animate-marquee group-hover/marquee:[animation-play-state:paused]">
          {[0, 1].map((n) => (
            <ul key={n} className="flex shrink-0 items-center">
              {marquee.map((item) => (
                <li
                  key={item}
                  className="flex items-center font-display text-xl font-medium text-muted transition-colors hover:text-accent md:text-2xl"
                >
                  <span className="px-7">{item}</span>
                  <span className="text-accent">✦</span>
                </li>
              ))}
            </ul>
          ))}
        </div>
      </div>
    </section>
  );
}

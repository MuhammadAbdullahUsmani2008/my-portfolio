import { ArrowUpRight } from "lucide-react";
import { experience } from "../data/portfolioData";
import { Reveal, SectionHeading } from "./ui";

export default function Experience() {
  return (
    <section id="experience" className="mx-auto max-w-6xl px-5 pb-24 md:px-8 md:pb-32">
      <SectionHeading index="02" label="Experience" title="Where I've been working." />

      <ol className="border-t border-line">
        {experience.map((job, i) => (
          <li
            key={job.id}
            className="group grid gap-5 border-b border-line py-8 md:grid-cols-[1fr_2fr] md:gap-10 md:py-10"
          >
            <Reveal delay={i * 0.05}>
              <p className="font-mono text-xs uppercase tracking-[0.15em] text-accent">{job.period}</p>
              <h3 className="mt-3 font-display text-2xl font-semibold tracking-tight transition-transform duration-300 group-hover:translate-x-1.5 md:text-3xl">
                {job.company}
              </h3>
              <p className="mt-1 text-[15px] text-muted">{job.role}</p>
              {job.link && (
                <a
                  href={job.link}
                  target="_blank"
                  rel="noreferrer"
                  className="mt-3 inline-flex items-center gap-1 font-mono text-xs text-dim transition-colors hover:text-accent"
                >
                  {job.host}
                  <ArrowUpRight size={13} />
                </a>
              )}
            </Reveal>
            <Reveal delay={i * 0.05 + 0.1} as="ul" className="space-y-3 self-center">
              {job.points.map((point) => (
                <li key={point} className="flex gap-3 leading-relaxed text-muted">
                  <span aria-hidden="true" className="mt-[0.6em] h-1.5 w-1.5 shrink-0 rounded-full bg-accent" />
                  <span>{point}</span>
                </li>
              ))}
            </Reveal>
          </li>
        ))}
      </ol>
    </section>
  );
}

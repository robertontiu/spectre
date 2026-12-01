import type { Metadata } from "next";
import Link from "next/link";
import { Footer } from "@/components/footer";
import { bankLibraries } from "@/lib/credits";
import { SITE_NAME, trackPath } from "@/lib/site";
import { tracks } from "@/lib/tracks";

const description = "The third-party voices, instruments and melodies heard in Spectre's tracks, and their licences.";

export const metadata: Metadata = {
  title: "Credits",
  description,
  alternates: { canonical: "/credits" },
  openGraph: {
    type: "website",
    url: "/credits",
    siteName: SITE_NAME,
    title: "Credits · Spectre",
    description,
    locale: "en",
  },
  twitter: { card: "summary_large_image", title: "Credits · Spectre", description },
};

const linkClass = "text-ice underline decoration-[rgba(190,230,255,.35)] underline-offset-3 hover:decoration-current";

const sectionTitle = "m-0 font-display text-[18px] leading-[1.2] font-semibold";

/**
 * Credits: every track's third-party attributions (from `data/tracks.json`, the same lines as
 * the track's info dialog), then the sampled instrument libraries the studio's genre pools use
 * (from `data/credits.json`, generated from the engine's catalogue).
 */
export default function CreditsPage() {
  const credited = tracks.filter((t) => t.credits);
  return (
    <main className="mx-auto max-w-[760px] px-[max(16px,env(safe-area-inset-left,0px))] pt-12 pb-14">
      <p className="m-0 text-[13px]">
        <Link href="/" className={linkClass}>
          Spectre
        </Link>
      </p>
      <h1 className="mt-3 mb-2 font-display text-[clamp(28px,4vw,40px)] leading-[1.05] font-extrabold tracking-[-.01em]">
        Credits
      </h1>
      <p className="m-0 text-[15px] text-[rgba(223,243,245,.7)]">
        Spectre plays third-party instrument libraries first and its own synthesizers as the fallback; its tracks so
        far are mostly its own synthesizers. These are the third-party voices, sampled instruments and melodies its
        tracks use, with their licences.
      </p>

      <section className="mt-10" aria-labelledby="by-track">
        <h2 id="by-track" className={sectionTitle}>
          By track
        </h2>
        {credited.length === 0 ? (
          <p className="text-[14px] text-[rgba(223,243,245,.6)]">No track uses third-party material yet.</p>
        ) : (
          <ul className="m-0 mt-4 grid list-none gap-5 p-0">
            {credited.map((t) => (
              <li key={t.id}>
                <Link href={trackPath(t)} className={`${linkClass} font-semibold`}>
                  {t.title}
                </Link>
                <ul className="m-0 mt-1 grid list-none gap-1 p-0 text-[14px] leading-[1.45] text-[rgba(223,243,245,.8)]">
                  {t.credits!.map((c) => (
                    <li key={c.text}>
                      {c.url ? (
                        <a href={c.url} target="_blank" rel="noopener noreferrer" className={linkClass}>
                          {c.text}
                        </a>
                      ) : (
                        c.text
                      )}
                    </li>
                  ))}
                </ul>
              </li>
            ))}
          </ul>
        )}
      </section>

      <section className="mt-10" aria-labelledby="instruments">
        <h2 id="instruments" className={sectionTitle}>
          Sampled instruments
        </h2>
        {bankLibraries.length === 0 ? (
          <p className="text-[14px] text-[rgba(223,243,245,.6)]">
            None yet: every instrument so far is one of Spectre&apos;s own synthesizers.
          </p>
        ) : (
          <ul className="m-0 mt-4 grid list-none gap-5 p-0">
            {bankLibraries.map((l) => (
              <li key={l.id} className="text-[14px] leading-[1.45] text-[rgba(223,243,245,.8)]">
                <a href={l.page} target="_blank" rel="noopener noreferrer" className={`${linkClass} font-semibold`}>
                  {l.title}
                </a>{" "}
                by {l.author}
                {l.attribution && <p className="m-0 mt-1">{l.attribution}</p>}
                <p className="m-0 mt-1">
                  Licence:{" "}
                  <a href={l.licence.url} target="_blank" rel="noopener noreferrer" className={linkClass}>
                    {l.licence.name}
                  </a>
                </p>
              </li>
            ))}
          </ul>
        )}
      </section>
      <Footer />
    </main>
  );
}

import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { SpectrePage } from "@/components/spectre-page";
import { trackSlug } from "@/lib/site";
import { findTrack, trackMetadata } from "@/lib/track-meta";
import { eraTracks } from "@/lib/tracks";

/**
 * Every v2 track has a page here, built at compile time; other slugs are 404s. The v1 tracks
 * moved to /v1/<slug>: their old links here redirect there (next.config.ts), before this route.
 */
export const dynamicParams = false;

const v2 = eraTracks("v2");

export function generateStaticParams() {
  return v2.map((t) => ({ slug: trackSlug(t) }));
}

export async function generateMetadata({ params }: PageProps<"/track/[slug]">): Promise<Metadata> {
  const found = findTrack(v2, (await params).slug);
  return found ? trackMetadata(found.track) : {};
}

/** A track link opens the player on that track, ready to play (no autoplay). */
export default async function TrackPage({ params }: PageProps<"/track/[slug]">) {
  const found = findTrack(v2, (await params).slug);
  if (!found) notFound();
  return <SpectrePage era="v2" initial={found.index} />;
}

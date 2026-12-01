import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { SpectrePage } from "@/components/spectre-page";
import { trackSlug } from "@/lib/site";
import { findTrack, trackMetadata } from "@/lib/track-meta";
import { eraTracks } from "@/lib/tracks";

/** Every v1 track has a page here, built at compile time; other slugs are 404s. */
export const dynamicParams = false;

const v1 = eraTracks("v1");

export function generateStaticParams() {
  return v1.map((t) => ({ slug: trackSlug(t) }));
}

export async function generateMetadata({ params }: PageProps<"/v1/[slug]">): Promise<Metadata> {
  const found = findTrack(v1, (await params).slug);
  return found ? trackMetadata(found.track) : {};
}

/** A track link opens the v1 player on that track, ready to play (no autoplay). */
export default async function V1TrackPage({ params }: PageProps<"/v1/[slug]">) {
  const found = findTrack(v1, (await params).slug);
  if (!found) notFound();
  return <SpectrePage era="v1" initial={found.index} />;
}

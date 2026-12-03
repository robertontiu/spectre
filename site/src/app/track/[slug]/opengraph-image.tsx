import { trackCard } from "@/components/track-card";
import { trackSlug } from "@/lib/site";
import { eraTracks } from "@/lib/tracks";

export const alt = "Spectre: the track's title over a ghostly field in its colours";
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

/** Only the built cards; other slugs are 404s. */
export const dynamicParams = false;

const v2 = eraTracks("v2");

export function generateStaticParams() {
  return v2.map((t) => ({ slug: trackSlug(t) }));
}

/** The v2 track's share card. */
export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  return trackCard(v2.find((t) => trackSlug(t) === slug) ?? v2[0]);
}

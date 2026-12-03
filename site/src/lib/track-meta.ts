import type { Metadata } from "next";
import { trackDescription } from "./format";
import { SITE_NAME, trackAudioUrl, trackPath, trackSlug } from "./site";
import type { Track } from "./tracks";

/** The track among `list` whose slug is `slug`, with its index there (the player's opening track). */
export const findTrack = (list: readonly Track[], slug: string) => {
  const index = list.findIndex((t) => trackSlug(t) === slug);
  return index < 0 ? null : { index, track: list[index] };
};

/** A track page's metadata: its canonical URL, the Open Graph song card and og:audio. */
export function trackMetadata(track: Track): Metadata {
  const title = `Spectre – ${track.title}`;
  const description = trackDescription(track);
  return {
    title: { absolute: title },
    description,
    alternates: { canonical: trackPath(track) },
    openGraph: {
      type: "music.song",
      url: trackPath(track),
      siteName: SITE_NAME,
      title,
      description,
      locale: "en",
      duration: Math.round(track.duration),
      audio: [{ url: trackAudioUrl(track), type: "audio/mpeg" }],
    },
    twitter: { card: "summary_large_image", title, description },
  };
}

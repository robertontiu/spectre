import type { MetadataRoute } from "next";
import { SITE_URL, eraPath, trackPath } from "@/lib/site";
import { ERAS, tracks } from "@/lib/tracks";

export const dynamic = "force-static";

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    ...ERAS.map((era) => ({
      url: `${SITE_URL}${eraPath(era) === "/" ? "" : eraPath(era)}`,
      changeFrequency: "weekly" as const,
      priority: era === "v2" ? 1 : 0.9,
    })),
    { url: `${SITE_URL}/credits`, changeFrequency: "monthly", priority: 0.3 },
    ...tracks.map((t) => ({ url: `${SITE_URL}${trackPath(t)}`, changeFrequency: "monthly" as const, priority: 0.8 })),
  ];
}

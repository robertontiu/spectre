import type { MetadataRoute } from "next";
import { SITE_URL, eraPath, trackPath } from "@/lib/site";
import { ERAS, eraTracks, tracks } from "@/lib/tracks";

export const dynamic = "force-static";

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    // An era without tracks is left out: while v2 has none, / redirects to /v1.
    ...ERAS.filter((era) => eraTracks(era).length > 0).map((era) => ({
      url: `${SITE_URL}${eraPath(era) === "/" ? "" : eraPath(era)}`,
      changeFrequency: "weekly" as const,
      priority: era === "v2" ? 1 : 0.9,
    })),
    { url: `${SITE_URL}/credits`, changeFrequency: "monthly", priority: 0.3 },
    ...tracks.map((t) => ({ url: `${SITE_URL}${trackPath(t)}`, changeFrequency: "monthly" as const, priority: 0.8 })),
  ];
}

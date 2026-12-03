import { readFileSync } from "node:fs";
import type { NextConfig } from "next";

/**
 * `SPECTRE_EXPORT=1 next build` writes a fully static site to out/. It has no server, so
 * no audio route: the masters are copied into it (scripts/sync-tracks.mjs) and played
 * from tracks/. A normal build is what Vercel runs; it plays audio through
 * /api/track/<slug> (the S3 bucket, or local copies while no bucket is configured).
 */
const staticExport = process.env.SPECTRE_EXPORT === "1";

/**
 * The v1 tracks moved from /track/<slug> to /v1/<slug> (2026-12-01). Their old share links
 * (`/track/<slug>`, the form the share button and the address bar handed out) were shared
 * publicly, so each redirects permanently (308) to the new page; the query string (`?genre=`)
 * is carried along. Only the v1 slugs redirect: /track/<slug> stays the page of a v2 track.
 * Other old forms (the share card image, trailing slashes beyond Next's own normalising)
 * only moved, without redirects (the owner's decision). A static export has no server and
 * so no redirects.
 */
const tracks: { era?: string; file: string }[] = JSON.parse(
  readFileSync(new URL("./data/tracks.json", import.meta.url), "utf8"),
);

function v1ShareRedirects() {
  return tracks
    .filter((t) => t.era === "v1")
    .map((t) => t.file.replace(/\.mp3$/, ""))
    .map((slug) => ({ source: `/track/${slug}`, destination: `/v1/${slug}`, permanent: true }));
}

/**
 * While no v2 track is published, the home page sends visitors to the v1 playlist with a
 * temporary redirect (307, owner 2026-12-03). It goes away by itself once tracks.json has
 * a v2 track again.
 */
function emptyHomeRedirect() {
  return tracks.some((t) => t.era === "v2") ? [] : [{ source: "/", destination: "/v1", permanent: false }];
}

const nextConfig: NextConfig = {
  output: staticExport ? "export" : undefined,
  env: { NEXT_PUBLIC_SPECTRE_STATIC_AUDIO: staticExport ? "1" : "" },
  // Server-only files are named *.server.ts (the audio route): a static export cannot
  // hold them, so it leaves that extension out and the route with it.
  pageExtensions: staticExport ? ["tsx", "ts", "jsx", "js"] : ["tsx", "ts", "jsx", "js", "server.ts"],
  redirects: staticExport ? undefined : async () => [...emptyHomeRedirect(), ...v1ShareRedirects()],
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;

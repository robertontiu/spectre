import Link from "next/link";
import type { Era } from "@/lib/tracks";

/**
 * The pill in the top left corner (mirroring the GitHub pill) that links the two playlists:
 * "v1" on the root's v2 playlist leads to the archive, "v2" on /v1 leads back to the root.
 */
export function EraLink({ era }: { era: Era }) {
  const [href, label, aria] = era === "v1" ? ["/", "v2", "The v2 tracks"] : ["/v1", "v1", "The v1 tracks"];
  return (
    <Link
      href={href}
      aria-label={aria}
      className="absolute top-[max(14px,env(safe-area-inset-top,0px))] left-[max(14px,env(safe-area-inset-left,0px))] z-3 inline-flex min-h-11 items-center rounded-[22px] border border-[rgba(190,230,255,.22)] bg-[rgba(13,17,28,.55)] px-4 text-[14px] font-semibold text-ice no-underline shadow-[0_0_14px_rgba(140,215,255,.08)] transition-[border-color,box-shadow,background] duration-200 ease-[ease] hover:border-[rgba(215,248,255,.5)] hover:bg-[rgba(18,24,38,.7)] hover:shadow-[0_0_22px_rgba(140,215,255,.28)] focus-visible:outline-offset-3"
    >
      {label}
    </Link>
  );
}

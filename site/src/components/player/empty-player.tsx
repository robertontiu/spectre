import Link from "next/link";
import { PlayerCard } from "./player-card";
import "./player.css";

/**
 * The player card of a playlist with no tracks yet (the v2 playlist until the owner publishes
 * its first track): the same card, with a line and a link to the v1 archive in place of the
 * player.
 */
export function EmptyPlayer() {
  return (
    <PlayerCard>
      <i className="edge" aria-hidden="true" />
      <div className="pt-[18px]">
        <h3 className="m-0 mb-3 font-display text-[18px] leading-[1.2] font-semibold">Tracks</h3>
        <p className="m-0 rounded-[14px] bg-white/5 px-4 py-3.5 text-mute">
          No tracks yet.{" "}
          <Link href="/v1" className="text-ice underline-offset-3 hover:underline">
            Listen to the earlier tracks
          </Link>
        </p>
      </div>
    </PlayerCard>
  );
}

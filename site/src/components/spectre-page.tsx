import { Atmosphere } from "@/components/atmosphere/atmosphere";
import { Badge } from "@/components/brand/badge";
import { GithubBadge } from "@/components/brand/github-badge";
import { Logotype } from "@/components/brand/logotype";
import { EraLink } from "@/components/brand/era-link";
import { Footer } from "@/components/footer";
import { EmptyPlayer } from "@/components/player/empty-player";
import { Player } from "@/components/player/player";
import { PlayerProvider } from "@/components/player/player-context";
import { IS_PREVIEW } from "@/lib/site";
import { type Era, eraTracks } from "@/lib/tracks";

type SpectrePageProps = {
  /** The playlist: "v2" (the root and /track/<slug>) or "v1" (the archive, /v1 and /v1/<slug>). */
  era: Era;
  /** Index of the track to open with. */
  initial?: number;
  /** Start it at once (track links). */
  autoplay?: boolean;
};

/**
 * The whole site: a brand banner over a fixed ghostly backdrop, and the player of one playlist
 * (an empty card while the playlist has no tracks). The pill top left links the other playlist.
 */
export function SpectrePage({ era, initial = 0, autoplay = false }: SpectrePageProps) {
  const tracks = eraTracks(era);
  return (
    <PlayerProvider tracks={tracks} initial={initial} autoplay={autoplay}>
      <Atmosphere />
      <header className="relative isolate grid min-h-[clamp(340px,60svh,660px)] items-end overflow-x-clip">
        {!IS_PREVIEW && <EraLink era={era} />}
        <GithubBadge />
        <div className="relative z-1 mx-auto w-full max-w-[960px] px-[max(16px,env(safe-area-inset-left,0px))] pt-10 pb-[calc(var(--lift)+8px)]">
          <Badge />
          <Logotype />
        </div>
      </header>
      <main className="relative isolate flow-root pb-14">
        {tracks.length ? <Player /> : <EmptyPlayer />}
        <Footer />
      </main>
    </PlayerProvider>
  );
}

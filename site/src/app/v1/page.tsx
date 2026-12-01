import type { Metadata } from "next";
import { SpectrePage } from "@/components/spectre-page";
import { SITE_DESCRIPTION, SITE_NAME } from "@/lib/site";
import card from "../opengraph-image.jpg";

const title = `${SITE_NAME} v1`;
/** As in app/opengraph-image.alt.txt. */
const CARD_ALT =
  "Spectre: a hooded wraith badge over the smoky SPECTRE logotype in moonlit mist, above the music player";
/** The site's share card (app/opengraph-image.jpg): a page's own openGraph replaces the inherited one. */
const images = [{ url: card.src, width: card.width, height: card.height, alt: CARD_ALT }];

export const metadata: Metadata = {
  title: { absolute: title },
  alternates: { canonical: "/v1" },
  openGraph: {
    type: "website",
    url: "/v1",
    siteName: SITE_NAME,
    title,
    description: SITE_DESCRIPTION,
    locale: "en",
    images,
  },
  twitter: { card: "summary_large_image", title, description: SITE_DESCRIPTION, images },
};

/** The v1 archive: every track made with the v1 workflow, in the original player. */
export default function V1() {
  return <SpectrePage era="v1" />;
}

import Link from "next/link";
import { IS_PREVIEW } from "@/lib/site";

export function Footer() {
  return (
    <footer className="mx-auto mt-[22px] max-w-[860px] px-4 text-center">
      <p className="m-0 text-[13px] tracking-[.01em] text-[rgba(223,243,245,.4)]">
        &copy; 2026 Robert Ontiu
        {/* Preview exports keep only the home page (scripts/preview-export.mjs). */}
        {!IS_PREVIEW && (
          <>
            {" · "}
            <Link href="/credits" className="text-inherit underline-offset-3 hover:underline">
              Credits
            </Link>
          </>
        )}
      </p>
    </footer>
  );
}

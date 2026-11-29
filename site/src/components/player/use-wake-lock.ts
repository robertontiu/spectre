"use client";

import { useEffect } from "react";

/**
 * Keeps the screen awake while `active` (the player is playing), via the Screen Wake Lock API.
 * The browser drops the lock whenever the tab is hidden, so it is asked for again when the page
 * becomes visible. Unsupported browsers, or a refused request (battery saver, no user
 * activation), just let the device sleep as usual.
 */
export function useWakeLock(active: boolean) {
  useEffect(() => {
    if (!active || typeof navigator === "undefined" || !("wakeLock" in navigator)) return;
    let lock: WakeLockSentinel | null = null;
    let cancelled = false;

    const acquire = async () => {
      if (document.visibilityState !== "visible" || (lock && !lock.released)) return;
      try {
        const next = await navigator.wakeLock.request("screen");
        if (cancelled) void next.release();
        else lock = next;
      } catch {
        // Refused or unsupported here: nothing to do.
      }
    };
    const onVisibility = () => void acquire();

    void acquire();
    document.addEventListener("visibilitychange", onVisibility);
    return () => {
      cancelled = true;
      document.removeEventListener("visibilitychange", onVisibility);
      void lock?.release().catch(() => {});
      lock = null;
    };
  }, [active]);
}

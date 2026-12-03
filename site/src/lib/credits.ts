import data from "../../data/credits.json";

/**
 * One sampled instrument library from Spectre's instrument bank, as generated into
 * `data/credits.json` by `python3 ../tools/engine_assets.py bank credits --site` (from
 * `engine/third_party.json`, `engine/bank.json` and the genre pools). Only libraries a genre
 * pool uses are listed; libraries under licences that ask for attribution (CC BY) carry the
 * attribution line their licence asks for.
 */
export type BankLibrary = {
  id: string;
  title: string;
  author: string;
  /** The library's own page (its source). */
  page: string;
  licence: { name: string; spdx: string; url: string };
  /** The attribution the licence asks for, or null (CC0, public domain). */
  attribution: string | null;
  /** The genre pools and roles it fills. */
  uses: { genre: string; role: string }[];
};

const isHttp = (u: unknown) => typeof u === "string" && /^https?:\/\/\S+$/.test(u);

/** The generated file, checked: a malformed entry stops the build, like tracks.json. */
function checkLibrary(l: unknown, i: number): BankLibrary {
  const fail = (why: string): never => {
    throw new Error(`data/credits.json: library ${i} is invalid: ${why} (regenerate it, do not edit it by hand)`);
  };
  const r = l as BankLibrary;
  if (!r || typeof r !== "object") fail("not an object");
  for (const k of ["id", "title", "author"] as const) if (typeof r[k] !== "string" || !r[k]) fail(`no ${k}`);
  if (!isHttp(r.page)) fail("page is not an http(s) URL");
  if (!r.licence || typeof r.licence.name !== "string" || !isHttp(r.licence.url)) fail("bad licence");
  if (r.attribution !== null && (typeof r.attribution !== "string" || !r.attribution)) fail("bad attribution");
  if (!Array.isArray(r.uses)) fail("uses is not an array");
  return r;
}

export const bankLibraries: BankLibrary[] = (data.libraries as unknown[]).map(checkLibrary);

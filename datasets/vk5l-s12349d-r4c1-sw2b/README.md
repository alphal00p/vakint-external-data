# Dataset vk5l-s12349d-r4c1-sw2b: second stage of the hard-terminal rows of vk5l-s12349d-r4c1

A superset of `vk5l-s12349d-r4c1-sw2a` (release `data-5l-vk5l-s12349d-r4c1-sw2a`): its stored sweep data with every published row byte-identical (the 2 rows files that receive rows change only by the added row and their own digest field, and INDEX.json by their digests; every other file is byte-identical), plus 2 rows of hard terminals in 2 families (0 of them composed). The p library `p-library-1-5` and its catalogue are those of `vk5l-s12349d-r4c1` (package revision `vk5l-s12349d-r4`), unchanged; the rows are bound to its identity. The same rows are published bound to the r3 library as `vk5l-s12349d-r3c1-sw2b` (release `data-5l-vk5l-s12349d-r3c1-sw2b`): `vk5l-s12349d-r3c1` and `vk5l-s12349d-r4c1` have the same terminals and masters, so a row is a correct row for both; only the identity it is bound to differs. This directory holds `INDEX.json` (schema `vakint.external-data.sweep-data-replacement.v1`: the published states the
release starts from, `vk5l-s12349d-r4c1-sw2a` and `vk5l-s12349d-r4c1`, and the records of every file of the new state), `p_integral-manifest.json`
(the new area manifest), `SHA256SUMS` (the release assets), `hard-rows.tsv` (the per-row list) and `composed-checks.tsv` (the
records of the composed rows).

**Add-only series.** A row, once released, never changes. Each later stage (sw2c, ...) holds every row of this one, byte-identical, and is installed as its own new directory. An installed directory is never edited.

Pins: the data digest changes (root manifest `ba1daf8ce6707b01d1b2aef562113885578e4fbed95115de754f93d57ee30ec0`, was `8bf9712e8497ad073c500da8ffddb37538a9e7b8d43e4a0f1a5fb9f0ac7a1cbd`; area manifest `1a326a94f7dceb931ad6080eb83eb554b445dbd0b50d0ef1b960e470c94b694d`, was `29c7aa8bdd2831d4c479ad558ccd9ec16e8a812fe0385a682cd81a3e59acc9c7`; sweep `INDEX.json` `e7b6a7749aab045d86e093613fb74410b87d8d801b24cc423232a070e9dd32fb`, was `164943cfe256b364b8e74a857b3221fa64be8c64678b7ead24990e5020abd186`) and so does the library path (the new directory). The library's content does not: `p_library_sha256` stays `826e3ca15e2e601b1e183c33df704782114cca93b53753459575a10bb0cf463a`. The cache rule of `vk5l-s12349d-r4c1` applies unchanged: delete step and recipe caches, resume states and p checkpoints written under the r4 identity by a pre-release copy of the library before the first run on it.

## Rows added
| presentation | family | rows in sw2a | added | rows now | terminals of the bases |
|---:|---|---:|---:|---:|---:|
| 46 | `P6060726d8885b4d8_e1` | 502 | 1 | 503 | 503 |
| 76 | `Pcf742ca25d7a22c0_e1` | 888 | 1 | 889 | 892 |

Every other family's rows file is byte-identical to `vk5l-s12349d-r4c1-sw2a`'s; see [its description](../vk5l-s12349d-r4c1-sw2a/README.md) for the
content of all 64 families. The 2 new rows of this stage, and those of the earlier stages: `hard-rows.tsv` (its column `release` names the stage that first carries a row).

## How it was checked
- Every added row is the line of a store written by RustRed's engine. Its blake3 line checksum was recomputed and matches. It is a row of a terminal of the family's bases, it names only the 232 terminals of the library (no extra terminal of a later library revision) and it has the shape of a row [measured: the staging tool].
- Add-only: every file of the sw2a sweep data is present. Every file other than the two changed rows files and `INDEX.json` is byte-identical. In the two changed files every row of sw2a is identical, and the only new rows are the 2 of this stage [measured].
- RustRed's seal left both new rows as they were (the text of each sealed row is that of its source line); each is value-equal on every term to its source row at 5 random d mod 2^61-1, with equal conditions, keys reduced outside and dimension [measured].
- The repository's checker (`tools/sweep_data.py check`: inventory, schemas, content digests, cross references, every coefficient read, every result certified at every value) passed on the staged data of both keyings and again in the release assembly [measured].
- RustRed's verify (`tangent-sweep-data verify --library`) of the 2 new rows against the published library of each keying: every term of every row names a terminal of that library (by id, node and key) and every coefficient parses in the library's context. This is a membership and read-back check, NOT a value check (a changed coefficient would pass); the values rest on the checks around it. Both keyings: rc 0; the verified rows are identical to those of the release [measured].
- Both new rows are exact table walks by the engine on the r4 tables. Each has a second route, the walk of the same key through extra terminals declared by a candidate later library revision (not released), and each is value-equal to it on every term at 5 random d mod 2^61-1 [measured]. That route's producer also compared them exactly over Z[d] [read].
- The rows of the two keyings are identical; only the identity they are bound to differs [measured].
- Install test from the published `vk5l-s12349d-r4c1` directory with `vk5l-s12349d-r4c1-sw1` applied (read-only files): all 6,946 library files are hard-linked (37 s). The downloaded files were checked against `SHA256SUMS`, unpacked and installed with the three commands above. The printed root manifest sha256 is the release's. A second install into the same directory is refused. No file or directory of the new directory is writable. Every library and sweep-data file the new area manifest lists (7,079) re-hashes to it, and none of them is missing or unlisted; the manifest's ordered-cache entries, unchanged from the dataset, are not part of these releases. The base directory is unchanged [measured].

## Known limits
Box 46 (`P6060726d8885b4d8_e1`) is now complete: every terminal of its basis has a row. Box 76 (`Pcf742ca25d7a22c0_e1`) still lacks some rows (see the counts above), among them a rank-1 key of T270, whose direct walk does not yet fit the memory bound; a request that reaches a terminal without a row goes through the tables at its cost. The nine dotted 14-line corner terminals are not changed by this release: their missing values sit in the master catalogue, not in the sweep data. Two shipped rules of the r4 tables rest on numeric certificates only, accepted on numeric certificates: T064e rule 361 (its exact certificate run ended at its 6 h limit without a record) and T108p4 rule 216 (the exact replay of its certificate failed with an error, not with a mismatch). Both pass the two numeric certificate sets, and each is exercised by 9 compared keys, all equal to r3c1. Every other kept rule of T064e is exact-certified (384 of 385).

## Install
```sh
gh release download data-5l-vk5l-s12349d-r4c1-sw2b --repo alphal00p/vakint-external-data --dir sw2b --pattern '*sweep-data.tar.gz' --pattern SHA256SUMS --pattern README.txt
cd sw2b && sha256sum -c --ignore-missing SHA256SUMS && tar -xzf vk5l-s12349d-r4c1-sw2b-sweep-data.tar.gz
python3 -I vk5l-s12349d-r4c1-sw2b/install_sweep_data.py <directory you use now> <new directory>
```

`<directory you use now>` is any revision directory of `vk5l-s12349d-r4c1` (bare, with `vk5l-s12349d-r4c1-sw1` applied, or installed from an earlier stage). Its library is checked file by
file (sha256 and size) against this release's area manifest, and the tool refuses before writing anything if any file differs. The
library is then hard-linked into the new directory where the base file is read-only (no write bit); it is copied instead where
the base file is writable, with `--copy`, across file systems, or where the system refuses the link (for example a file of
another account). Every file of the new directory is read-only. The new directory receives this release's two manifests
and its sweep data, is made read-only (directories r-x, files r--) and appears in one rename. The tool prints the new root
manifest's sha256, `ba1daf8ce6707b01d1b2aef562113885578e4fbed95115de754f93d57ee30ec0`. Nothing existing is written.

Vakint reads the data only while its tangent-field sweep is on (`VakintSettings::rustred_p_sweep`: policy `WhenRefused` or
`Always`; `data` `FromExternalData`, the default, which checks every file against the area manifest). A request whose terminal
has a stored row takes that row instead of the tables. A terminal without a row still goes through the tables, at its cost.

Learns: unchanged; use those of `data-5l-vk5l-s12349d-r4c1-sw1` (its learns manifest also names the archives hosted by `data-5l-vk5l-s12349d-r3c1-sw1`).

## Correction (2026-12-05): what a second route guards
A second route of a row reduces its top sectors (12 lines and more) separately from the first (a direct walk, a composition c x C + R, a level-by-level assembly, or extra terminals declared by a candidate later library revision), and it ran separately (other runs, other engine builds). So a second route that agrees guards against a fault in the steps at 12 lines and above and against a fault of a single run or binary. It does not guard against a fault in the tables below 12 lines or in the step that applies them: both routes reduce every sector below 12 lines with the same owners and the same tables (where one route used the r3c1 tables and the other the r4 tables, the two differ only in seven four-loop tables of 8 and 9 lines). Where the per-row list of this stage (`hard-rows.tsv`, unchanged) calls such a walk "independent", read it as described here; the cumulative per-row list of the later stage `vk5l-s12349d-r4c1-sw2d` words every row this way.

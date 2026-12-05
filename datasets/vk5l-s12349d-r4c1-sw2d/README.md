# Dataset vk5l-s12349d-r4c1-sw2d: fourth stage of the hard-terminal rows of vk5l-s12349d-r4c1

A superset of `vk5l-s12349d-r4c1-sw2c` (release `data-5l-vk5l-s12349d-r4c1-sw2c`): its stored sweep data with every published row byte-identical (the one rows file that receives a row changes only by the added row and its own digest field, and INDEX.json by its digest; every other file is byte-identical), plus 1 row of a hard terminal in 1 family (not composed). The p library `p-library-1-5` and its catalogue are those of `vk5l-s12349d-r4c1` (package revision `vk5l-s12349d-r4`), unchanged; the rows are bound to its identity. The same rows are published bound to the r3 library as `vk5l-s12349d-r3c1-sw2d` (release `data-5l-vk5l-s12349d-r3c1-sw2d`): `vk5l-s12349d-r3c1` and `vk5l-s12349d-r4c1` have the same terminals and masters, so a row is a correct row for both; only the identity it is bound to differs. This directory holds `INDEX.json` (schema `vakint.external-data.sweep-data-replacement.v1`: the published states the
release can be installed from, `vk5l-s12349d-r4c1-sw2c`, `vk5l-s12349d-r4c1-sw2b`, `vk5l-s12349d-r4c1-sw2a`, `vk5l-s12349d-r4c1-sw1` and `vk5l-s12349d-r4c1` (the bare dataset), and the records of every file of the new state), `p_integral-manifest.json`
(the new area manifest), `SHA256SUMS` (the release assets), `hard-rows.tsv` (the per-row list) and `composed-checks.tsv` (the
records of the composed rows).

**Add-only series.** A row, once released, never changes. Each later stage (sw2e, ...) holds every row of this one, byte-identical, and is installed as its own new directory. An installed directory is never edited.

Pins: the data digest changes (root manifest `939f6ad54283e1edc1c5556f186257879027ed64a96a69e21e6d53aeabbc58a2`, was `203992dfc7967dd6914a0c006b52ecefa961c68af9d31c1a07cf7450fb75c998`; area manifest `5b8a98085abf712f24ef4abe397506e927e08ae068c0f80566457c0d42ba4d55`, was `6778a155ba629ea22680edf75adecada236d68c44453d92727a3526f7b74fe1f`; sweep `INDEX.json` `fcef05e998665672877d7752131ca3d55347372b0be060971f2810a298f17ecb`, was `0dd69995f3655bbe37ff31ca2138cc55b3cb7415c57e9e9996eda0b7916a62a1`) and so does the library path (the new directory). The library's content does not: `p_library_sha256` stays `826e3ca15e2e601b1e183c33df704782114cca93b53753459575a10bb0cf463a`. The cache rule of `vk5l-s12349d-r4c1` applies unchanged: delete step and recipe caches, resume states and p checkpoints written under the r4 identity by a pre-release copy of the library before the first run on it.

## Rows added
| presentation | family | rows in sw2c | added | rows now | terminals of the bases |
|---:|---|---:|---:|---:|---:|
| 76 | `Pcf742ca25d7a22c0_e1` | 889 | 1 | 890 | 892 |

Every other family's rows file is byte-identical to `vk5l-s12349d-r4c1-sw2c`'s; see [its description](../vk5l-s12349d-r4c1-sw2c/README.md) for the
content of all 64 families. The 1 new row of this stage, and those of the earlier stages: `hard-rows.tsv` (its column `release` names the stage that first carries a row).

The column `routes` counts the routes by which a row was obtained that reduce its top sectors (12 lines and more) separately: 1 or 2; a recomposition of one route is not a second route. The two routes of a row differ in that step (a direct walk, a composition c x C + R, a level-by-level assembly, or extra terminals declared by a candidate later library revision) and ran separately (other runs, other engine builds). So a second route that agrees guards against a fault in the steps at 12 lines and above and against a fault of a single run or binary. It does not guard against a fault in the tables below 12 lines or in the step that applies them: both routes reduce every sector below 12 lines with the same owners and the same tables (where one route used the r3c1 tables and the other the r4 tables, the two differ only in seven four-loop tables of 8 and 9 lines).

## How it was checked
- Every added row is the line of a store written by RustRed's engine. Its blake3 line checksum was recomputed and matches. It is a row of a terminal of the family's bases, it names only the 232 terminals of the library (no extra terminal of a later library revision) and it has the shape of a row [measured: the staging tool].
- Add-only: every file of the sw2c sweep data is present. Every file other than the one changed rows file and `INDEX.json` is byte-identical. In the changed file every row of sw2c is identical, and the only new row is the one of this stage [measured].
- RustRed's seal left the new row as it was; it is value-equal on every term to its source row at 5 random d mod 2^61-1, with equal conditions, keys reduced outside and dimension [measured]. The rows of the two keyings are identical [measured].
- The repository's checker (`tools/sweep_data.py check`: inventory, schemas, content digests, cross references, every coefficient read, every result certified at every value) passed on the staged data of both keyings and again in the release assembly [measured].
- RustRed's verify (`tangent-sweep-data verify --library`) of the new row against the published library of each keying: every term names a terminal of that library (by id, node and key) and every coefficient parses in the library's context. This is a membership and read-back check, NOT a value check (a changed coefficient would pass); the value rests on the checks around it. Both keyings: rc 0; the verified row is identical to that of the release [measured].
- The new row (box 76, `[1^12,2,1,0^6]`, the 14-line terminal of T270 with a dot on line 12, the last open terminal of the six-loop box T270 B3) is an exact table walk of the key by the engine (RustRed f803f1240) on the r4 tables: 10,424,057,651 operations, a replay over 14 primes, 146 terms. It has ONE route: no second walk of this key exists yet, so its value rests on that one exact reduction and the engine's own certification [read: the producer's run record]. A pure IBP reduction by a separate program on the maximal cut and on all fourteen 13-line cuts, at two values of d and two primes, reproduces the row's coefficients of its 14- and 13-line terminals (9 of its 146 terms), with a negative control that fails [measured: the review of this stage]; nothing below 13 lines is covered by that check.
- The seven rows of box 75 first released in sw2c (keys in sectors of T256, assembled level by level) are not shipped again and do not change; each has gained a second route: a direct walk of the same key by the engine (RustRed f803f1240) on the r4 tables, one walk and replay per key, instead of the level step over 213 lower topologies. Each walk gives a row with the same 67 terms, exactly equal over Z[d] to the shipped row with a negative control that fails [read: the producer's comparison records], and value-equal on every term to the shipped bytes at 5 random d mod 2^61-1 [measured]. The guard lists differ: each walk has its own (499,395 to 499,398 guards), the shipped rows keep the union over the 213 walks (541,572 to 541,575, a superset). This includes the row of `[0,1^13,0,0,-1,0,0,0]`, whose value in sw2c rested on its one route. What these second routes guard and what they do not: the walk and the level step reduce the top sectors separately, but the lower sectors are reduced with the same tables below 12 lines in both routes (the walks on r4, the assembly on r3c1: the two differ only in seven four-loop tables of 8 and 9 lines). So the agreement guards the level step, the walk and the single runs, not the tables below 12 lines or the step that applies them. The per-row list shows the seven as "routes now 2".
- The rows of the two keyings are identical; only the identity they are bound to differs [measured].
- Install test from the published `vk5l-s12349d-r4c1` directory with `vk5l-s12349d-r4c1-sw1` applied (read-only files): all 6,946 library files are hard-linked (39 s). The downloaded files were checked against `SHA256SUMS`, unpacked and installed with the three commands above. The printed root manifest sha256 is the release's. A second install into the same directory is refused. No file or directory of the new directory is writable. Every library and sweep-data file the new area manifest lists (7,079) re-hashes to it, and none of them is missing or unlisted; the manifest's ordered-cache entries, unchanged from the dataset, are not part of these releases. The base directory is unchanged [measured].

## Known limits
Box 76 (`Pcf742ca25d7a22c0_e1`) has rows for 890 of its 892 terminals: `[1^14,0^5,-1]` of the row box and `[1^13,0^6,-1]` of the six-loop box T270 B3 follow in a later stage. Box 75 (`Pbc09329a50dbf2f3_e1`) has rows for 1,317 of its 1,332 terminals; its remaining T266 rows follow in a later stage. A request that reaches a terminal without a row goes through the tables at its cost. The new T270 row rests on one route (column `routes` of the per-row list): no second walk of its key exists yet; the cut check of its 14- and 13-line terms covers nothing below 13 lines. A second route (column `routes` of the per-row list) guards the steps at 12 lines and above and a fault of a single run or binary; it does not guard the tables below 12 lines or the step that applies them, which the two routes of every row share. The nine dotted 14-line corner terminals are not changed by this release: their missing values sit in the master catalogue, not in the sweep data. The learns do not include the learn of one further T267 box that is still running; it comes in a later stage. Two shipped rules of the r4 tables rest on numeric certificates only, accepted on numeric certificates: T064e rule 361 (its exact certificate run ended at its 6 h limit without a record) and T108p4 rule 216 (the exact replay of its certificate failed with an error, not with a mismatch). Both pass the two numeric certificate sets, and each is exercised by 9 compared keys, all equal to r3c1. Every other kept rule of T064e is exact-certified (384 of 385).

## Install
```sh
gh release download data-5l-vk5l-s12349d-r4c1-sw2d --repo alphal00p/vakint-external-data --dir sw2d --pattern '*sweep-data.tar.gz' --pattern SHA256SUMS --pattern README.txt
cd sw2d && sha256sum -c --ignore-missing SHA256SUMS && tar -xzf vk5l-s12349d-r4c1-sw2d-sweep-data.tar.gz
python3 -I vk5l-s12349d-r4c1-sw2d/install_sweep_data.py <directory you use now> <new directory>
```

`<directory you use now>` is any revision directory of `vk5l-s12349d-r4c1` (bare, with `vk5l-s12349d-r4c1-sw1` applied, or installed from an earlier stage). Its library is checked file by
file (sha256 and size) against this release's area manifest, and the tool refuses before writing anything if any file differs. The
library is then hard-linked into the new directory where the base file is read-only (no write bit); it is copied instead where
the base file is writable, with `--copy`, across file systems, or where the system refuses the link (for example a file of
another account). Every file of the new directory is read-only. The new directory receives this release's two manifests
and its sweep data, is made read-only (directories r-x, files r--) and appears in one rename. The tool prints the new root
manifest's sha256, `939f6ad54283e1edc1c5556f186257879027ed64a96a69e21e6d53aeabbc58a2`. Nothing existing is written.

Vakint reads the data only while its tangent-field sweep is on (`VakintSettings::rustred_p_sweep`: policy `WhenRefused` or
`Always`; `data` `FromExternalData`, the default, which checks every file against the area manifest). A request whose terminal
has a stored row takes that row instead of the tables. A terminal without a row still goes through the tables, at its cost.

## Learns
**Changed in this stage.** `vk5l-s12349d-r4c1-sw2d-learns.json` is the COMPLETE learns manifest of this line: 104 archives
(24,489,422,248 bytes), bound to this release's library identity, all made by one solver commit (RustRed `d8637b54a`) in one
layout (`v4.1.1.1`). It supersedes the manifest of `data-5l-vk5l-s12349d-r4c1-sw1` (103 archives); compared with it, it adds the new one: `vk5l-s12349d-r3c1-sw2d-learn-T270-201629-7.tar.zst` (a six-loop box of T270 in presentation 79, demand
`T270-201629-7`, 836 terminals, 7,556 structure files, 2,620,965,359 bytes), an asset of `data-5l-vk5l-s12349d-r3c1-sw2d` (the same file; it is not uploaded twice). This release's own `SHA256SUMS` names no learn archive, and `data-5l-vk5l-s12349d-r3c1-sw2d` is published before this release or together with it. Its record's
`learn.workers` (64) is the learn script's fixed text; that learn ran with 8 workers, and no stored value depends on it. An archive whose entry names `hosted_by` is an
asset of that release and is not uploaded again: 97 of `data-5l-vk5l-s12349d-r3c1-sw1`, 6 of `data-5l-vk5l-s12349d-r4c1-sw1`, 1 of
`data-5l-vk5l-s12349d-r3c1-sw2d`.

Two archives are above the size limit of a release asset and are published in parts: the new one (2 parts,
`vk5l-s12349d-r3c1-sw2d-learn-T270-201629-7.tar.zst.part-000` to `.part-001`) and `vk5l-s12349d-r4c1-sw1-learn-T276-047666-10.tar.zst` of `data-5l-vk5l-s12349d-r4c1-sw1`. Rebuild each next to the other archives
with `cat <archive>.part-* > <archive>` (`<archive>.parts.txt` lists the parts' sha256); the hosting release's `SHA256SUMS` and the learns manifest name the
WHOLE archive and check it as usual.

```sh
gh release download data-5l-vk5l-s12349d-r3c1-sw1 --repo alphal00p/vakint-external-data --dir learns --pattern '*-learn-*'
gh release download data-5l-vk5l-s12349d-r4c1-sw1 --repo alphal00p/vakint-external-data --dir learns --pattern '*-learn-*'
gh release download data-5l-vk5l-s12349d-r3c1-sw2d --repo alphal00p/vakint-external-data --dir learns --pattern '*-learn-*'
gh release download data-5l-vk5l-s12349d-r4c1-sw2d --repo alphal00p/vakint-external-data --dir learns --pattern '*-learns.json' --pattern install_learns.py --clobber
cd learns && cat vk5l-s12349d-r4c1-sw1-learn-T276-047666-10.tar.zst.part-* > vk5l-s12349d-r4c1-sw1-learn-T276-047666-10.tar.zst
cat vk5l-s12349d-r3c1-sw2d-learn-T270-201629-7.tar.zst.part-* > vk5l-s12349d-r3c1-sw2d-learn-T270-201629-7.tar.zst
python3 -I install_learns.py vk5l-s12349d-r4c1-sw2d-learns.json . [<cache root>]
```

`install_learns.py` checks every archive (size, sha256, layout, solver commit) and unpacks it into the lasting cache of vakint's
sweep (default `<vakint cache directory>/p_sweep`); of a structure file that several boxes of one family hold, the larger box's is
kept, whatever the order of the archives and of the install runs. Run into a cache root that already holds the learns of an earlier
release of this line, it gives the same tree as into an empty one. Never run an earlier learns manifest after this one.

How the learns were checked:
- The repository's learns check (one solver commit, the layout, the sha256 and size of every archive, and every hosted archive exactly as its hosting release's own learns manifest lists it, the new one included as `data-5l-vk5l-s12349d-r3c1-sw2d`'s manifest lists it) passed in staging and again in the release assembly [measured].
- Order: one install run in the manifest's order, and two runs (the three six-loop boxes first, then all archives in reversed order), give identical trees of 713,471 files; all 10,775 structure files that several boxes share are the larger box's [measured].
- Mixed history: the learns of `data-5l-vk5l-s12349d-r4c1-sw1` (its manifest, 103 archives) installed first and this manifest after them give the same tree as this manifest alone into an empty root: 713,471 files, identical [measured].
- Installed in the consumer's shape from the staged assets: one directory with the 103 published archives of `data-5l-vk5l-s12349d-r3c1-sw1` and `data-5l-vk5l-s12349d-r4c1-sw1` (their published bytes), the two parts of the new archive (assets of `data-5l-vk5l-s12349d-r3c1-sw2d`) and this release's manifest and `install_learns.py`; the parts concatenated, the archive's sha256 checked against the hosting release's `SHA256SUMS`, that of `data-5l-vk5l-s12349d-r3c1-sw2d` (OK), then the install command above into an empty root: 104 archives checked, none absent, 713,471 files, 429 s; the tree is identical, file for file, to the one the r3c1-keyed manifest installs [measured].

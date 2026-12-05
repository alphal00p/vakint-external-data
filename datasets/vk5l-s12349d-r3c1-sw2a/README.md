# Dataset vk5l-s12349d-r3c1-sw2a: first stage of the hard-terminal rows of vk5l-s12349d-r3c1

A superset of `vk5l-s12349d-r3c1-sw1` (release `data-5l-vk5l-s12349d-r3c1-sw1`): its stored sweep data with every published row byte-identical (the seven rows files that receive rows change only by the added lines, and INDEX.json by their digests; every other file is byte-identical), plus 21 rows of hard terminals in 7 families (11 of them composed). The p library `p-library-1-5` and its catalogue are those of `vk5l-s12349d-r3c1` (package revision `vk5l-s12349d-r3`), unchanged; the rows are bound to its identity. The same rows are published bound to the r4 library as `vk5l-s12349d-r4c1-sw2a` (release `data-5l-vk5l-s12349d-r4c1-sw2a`): `vk5l-s12349d-r3c1` and `vk5l-s12349d-r4c1` have the same terminals and masters, so a row is a correct row for both; only the identity it is bound to differs. This directory holds `INDEX.json` (schema `vakint.external-data.sweep-data-replacement.v1`: the published states the
release starts from, `vk5l-s12349d-r3c1-sw1` and `vk5l-s12349d-r3c1`, and the records of every file of the new state), `p_integral-manifest.json`
(the new area manifest), `SHA256SUMS` (the release assets), `hard-rows.tsv` (the per-row list) and `composed-checks.tsv` (the
records of the composed rows).

**Add-only series.** A row, once released, never changes. Each later stage (sw2b, ...) holds every row of this one, byte-identical, and is installed as its own new directory. An installed directory is never edited.

**Applying this release changes your data digest.** A campaign bound to `vk5l-s12349d-r3c1-sw1` pins data that this release replaces: the root manifest sha256 becomes `96ccb259b19cb5ea3fe8a6c7c72e7c36b26ad7d3a66f982c3b84ddf3ce939bf8` (was `f717837973200d25d64ed1f0554cd11279386b3250b8834fe9c531a1aaf20a57`), the area manifest sha256 `191569070f289d3fdbfa1e3803ad8f3e8fcde5c20a61f0a29ac4c61f8b5879ad` (was `06bd8aba06b6ee58c95ee7b5a291ceaab5dc4d87e36d18eabfab6a2badd3eb09`), the sweep data's `INDEX.json` `3808c166d8f027493aacde75e2dd7bb4cf5c6d666234f60f29c5aa48e1f5c986` (was `b8686da2510bb3becad9b2d99763d5e623761ef17c4cd77a72ab99752924b88c`). So the campaign's data pin moves with it. The library's content does not change (`p_library_sha256` stays `3ac863db73a414035d5a190c827e88370e43bc159cf29f2abc8ae23cc590ecc1`), but it is read from the new directory: point the program's p-library path (in vakint: `Vakint::load_p_library_directory`) at `<new directory>/p_integral/p-library-1-5`. The old directory stays as it was, so jobs still reading it are not disturbed.

## Rows added
| presentation | family | rows in sw1 | added | rows now | terminals of the bases |
|---:|---|---:|---:|---:|---:|
| 46 | `P6060726d8885b4d8_e1` | 501 | 1 | 502 | 503 |
| 55 | `P62b7d0ea55c4864e_e13` | 385 | 2 | 387 | 387 |
| 73 | `P94d07569bd0c1afa_e10` | 678 | 2 | 680 | 681 |
| 75 | `Pbc09329a50dbf2f3_e1` | 1,301 | 9 | 1,310 | 1,332 |
| 76 | `Pcf742ca25d7a22c0_e1` | 887 | 1 | 888 | 892 |
| 79 | `Pcf742ca25d7a22c0_e14` | 832 | 4 | 836 | 836 |
| 77 | `Pcf742ca25d7a22c0_e9` | 836 | 2 | 838 | 841 |

Every other family's rows file is byte-identical to `vk5l-s12349d-r3c1-sw1`'s; see [its description](../vk5l-s12349d-r3c1-sw1/README.md) for the
content of all 64 families. The 21 rows: `hard-rows.tsv`.

## How it was checked
- Every added row is the line of a store written by RustRed's engine. Its blake3 line checksum was recomputed and matches. It is a row of a terminal of the family's bases, it names only the 232 terminals of the library (no extra terminal of a later library revision) and it has the shape of a row [measured: the staging tool].
- Add-only: every file of the sw1 sweep data is present. Every file other than the seven changed rows files and `INDEX.json` is byte-identical. In the seven changed files every published row is identical, and the only new rows are the 21 of the list [measured].
- RustRed's seal rewrote the coefficients of 10 of the 21 rows in lowest terms. Each of the 21 sealed rows is value-equal on every term to its source row at 5 random d mod 2^61-1, with equal conditions, keys reduced outside and dimension [measured]. The rows of the two keyings are identical; only the identity they are bound to differs [measured].
- The repository's checker (`tools/sweep_data.py check`: inventory, schemas, content digests, cross references, every coefficient read, every result certified at every value) passed on the staged data of both keyings and again in the release assembly [measured].
- RustRed's verify (`tangent-sweep-data verify --library`) of the 21 new rows against the published library of each keying: every term of every row names a terminal of that library (by id, node and key) and every coefficient parses in the library's context. This is a membership and read-back check, NOT a value check (a changed coefficient would pass); the values rest on the checks around it. Both keyings: rc 0; the verified rows are identical to those of the release [measured].
- The 10 direct rows (exact table walks by the engine). 7 of them have a second route, and each is value-equal to it on every term at 5 random d mod 2^61-1 [measured]. For box 46, box 55 (slot 14 = 0) and box 73 (slot 12 = 0), the second route is a walk of the same key on the r4 tables by another run. For box 79's four rows it is the walk through extra terminals declared by a candidate later library revision (not released); that route's producer also compared them exactly over Z[d] [read]. The other 3 rows (box 55 with slot 13 = 0, box 73 with slot 14 = 0 and box 75's T266 row) rest on one route: no second walk of these keys exists [measured: store scan]. A fourth row rests on one route as well: box 76's composed row equals 1 x C, and C has no second walk (the per-row list says so).
- The 11 composed T241 rows (row = c x C + R, exact; C and R are rows of the engine): the record of each composition is in `composed-checks.tsv`. Each composition carries a value check at 4 values of d, and two further independent recompositions of all 87 terms were made (mod 2^61-1 at 3 values of d, and over Q at 2). For two representatives (box 75 with slot 5 = 0, box 77 with slot 14 = 0), a direct walk of the same key on the r4 tables is value-equal on every term at 5 random d mod 2^61-1 [read: the composition records; measured: the two comparisons].
- Rows are interchangeable between the keyings: a row computed on the r4 tables and stored under its r3c1 name was read by an r3c1 engine. The store was unchanged, the output was equal to the stored text, and it is value-equal on every term (87) to the r3c1 row of the same terminal; a planted difference was caught [measured].
- Install test from the published `vk5l-s12349d-r3c1` directory, whose files belong to another account than the installing one: the system refuses the hard links and all 6,946 library files are copied (34 s). The downloaded files were checked against `SHA256SUMS`, unpacked and installed with the three commands above. The printed root manifest sha256 is the release's. A second install into the same directory is refused. No file or directory of the new directory is writable. Every library and sweep-data file the new area manifest lists (7,079) re-hashes to it, and none of them is missing or unlisted; the manifest's ordered-cache entries, unchanged from the dataset, are not part of these releases. The base directory is unchanged [measured].
- vakint read the installed directory with its own library loader, as the production program does. The sweep data was found and bound to the library: 64 families, 1 result, every file checked against the area manifest. The stored certified T266 result was looked up by its demand digest `2d15518f3a70ea57...` and found. Its box now has 1,200 stored rows of its 1,208 terminals, against 1,199 in sw1. The run took 53 min with a 21.3 GiB peak [measured].

## Known limits
Boxes 55 (`P62b7d0ea55c4864e_e13`) and 79 (`Pcf742ca25d7a22c0_e14`) are now complete: every terminal of their bases has a row. In the other five changed families some hard terminals still have no row (see the counts above); a request that reaches one goes through the tables at its cost. Later stages add them. The nine dotted 14-line corner terminals (T266, T267, T270, T271, T273, T275, T276, T282 without a value; T278's known only through eps^-1) are not changed by this release: their missing values sit in the master catalogue, not in the sweep data.

## Install
```sh
gh release download data-5l-vk5l-s12349d-r3c1-sw2a --repo alphal00p/vakint-external-data --dir sw2a --pattern '*sweep-data.tar.gz' --pattern SHA256SUMS --pattern README.txt
cd sw2a && sha256sum -c --ignore-missing SHA256SUMS && tar -xzf vk5l-s12349d-r3c1-sw2a-sweep-data.tar.gz
python3 -I vk5l-s12349d-r3c1-sw2a/install_sweep_data.py <directory you use now> <new directory>
```

`<directory you use now>` is any revision directory of `vk5l-s12349d-r3c1` (bare, or with `vk5l-s12349d-r3c1-sw1` applied). Its library is checked file by
file (sha256 and size) against this release's area manifest, and the tool refuses before writing anything if any file differs. The
library is then hard-linked into the new directory where the base file is read-only (no write bit); it is copied instead where
the base file is writable, with `--copy`, across file systems, or where the system refuses the link (for example a file of
another account). Every file of the new directory is read-only. The new directory receives this release's two manifests
and its sweep data, is made read-only (directories r-x, files r--) and appears in one rename. The tool prints the new root
manifest's sha256, `96ccb259b19cb5ea3fe8a6c7c72e7c36b26ad7d3a66f982c3b84ddf3ce939bf8`. Nothing existing is written.

Vakint reads the data only while its tangent-field sweep is on (`VakintSettings::rustred_p_sweep`: policy `WhenRefused` or
`Always`; `data` `FromExternalData`, the default, which checks every file against the area manifest). A request whose terminal
has a stored row takes that row instead of the tables. A terminal without a row still goes through the tables, at its cost.

Learns: unchanged; use those of `data-5l-vk5l-s12349d-r3c1-sw1`.

## Correction (2026-12-05): what a second route guards
A second route of a row reduces its top sectors (12 lines and more) separately from the first (a direct walk, a composition c x C + R, a level-by-level assembly, or extra terminals declared by a candidate later library revision), and it ran separately (other runs, other engine builds). So a second route that agrees guards against a fault in the steps at 12 lines and above and against a fault of a single run or binary. It does not guard against a fault in the tables below 12 lines or in the step that applies them: both routes reduce every sector below 12 lines with the same owners and the same tables (where one route used the r3c1 tables and the other the r4 tables, the two differ only in seven four-loop tables of 8 and 9 lines). Where the per-row list of this stage (`hard-rows.tsv`, unchanged) calls such a walk "independent", read it as described here; the cumulative per-row list of the later stage `vk5l-s12349d-r3c1-sw2d` words every row this way.

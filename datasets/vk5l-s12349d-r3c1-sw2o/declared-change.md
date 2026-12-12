# vk5l-s12349d-r3c1-sw2o: the declared change of the master catalogue

File: `p_integral/p-library-1-5/p-master-catalogue.json`, the same file in both keyings (r3c1 and r4c1). The machine-readable form of
this text is `vk5l-s12349d-r3c1-sw2o-declared-change.json` (schema `p-master-catalogue.declared-change.v1`).

| catalogue | sha256 | bytes | data_version | carried by |
|---|---|---:|---|---|
| 6f642517 | `6f6425171b78a8e1401472e2f919eb597f4eb8c10e0dbeda5df6c8e6c9a42d3b` | 6,834,675 | `ggppss-5L-v4-rc7` | every published tree up to sw2m |
| e6e811f0 | `e6e811f03802f751d6657e3a1ed370af6d7eec3adcb0fc8d6fa3aa574c9f56c8` | 6,842,502 | `ggppss-5L-v4-rc8` | sw2n |
| 652a3af5 | `652a3af5f5d8fc98fdd2c879ca361242892591facf4edad8f4e36e10c3057538` | 30,776,999 | `ggppss-5L-v4-rc8` | this release, sw2o |

The data_version of 652a3af5 is the same string as that of e6e811f0: the two files are told apart by their sha256. sw2o is made on
sw2m, as sw2n was; the installer of this release accepts a base whose catalogue is 6f642517 (or already 652a3af5) and refuses one
whose catalogue is e6e811f0 before writing anything.

Definitions used below [read: the JSON]:
- row sha256: sha256 of the row as compact JSON (stored key order, separators , and :, UTF-8);
- closing-clause checksum: first 16 hex digits of BLAKE3 over the row's combination as compact JSON (stored key order).

## 1. Against sw2n's catalogue (e6e811f0 -> 652a3af5)

The header and all 289 master records are byte-identical (the same ids in the same order). 8 of the 232 terminal rows change, each
with its node, key and status unchanged; the other 224 rows are byte-identical [measured]:

| row | node | key | terms | in the old file | row sha256 old -> new |
|---:|---|---|---:|---|---|
| 192 | T266 | `[1^5,2,1^8,0^6]` | 1 -> 102 | one term naming `X(T266:1,1,1,1,1,2,1,1,1,1,1,1,1,1)` | `3ffd0f29d16104ee` -> `cee4d59f46a8627e` |
| 195 | T267 | `[1^13,2,0^6]` | 1 -> 509 | one term naming `X(T267:1,1,1,1,1,1,1,1,1,1,1,1,1,2)` | `8bee3619cf76fac5` -> `1bce85e20249f508` |
| 201 | T270 | `[1^12,2,1,0^6]` | 1 -> 157 | one term naming `X(T270:1,1,1,1,1,1,1,1,1,1,1,1,2,1)` | `d0744be17247d61b` -> `744fc9d42211b9f7` |
| 203 | T271 | `[1^8,2,1^5,0^6]` | 1 -> 1,293 | one term naming `X(T271:1,1,1,1,1,1,1,1,2,1,1,1,1,1)` | `2553b67489ae99e2` -> `5dd916dd3ba33e48` |
| 205 | T273 | `[1^10,2,1^3,0^6]` | 1 -> 489 | one term naming `X(T273:1,1,1,1,1,1,1,1,1,1,2,1,1,1)` | `ca7663ec2bfffdca` -> `41220c6ca6257ff4` |
| 207 | T275 | `[2,1^13,0^6]` | 1 -> 2,028 | one term naming `X(T275:2,1,1,1,1,1,1,1,1,1,1,1,1,1)` | `81819817e04d3bcf` -> `77aecf6d800b52bd` |
| 209 | T276 | `[1^2,2,1^11,0^6]` | 1 -> 2,359 | one term naming `X(T276:1,1,2,1,1,1,1,1,1,1,1,1,1,1)` | `bc76ff3b2760b17a` -> `f1cedff5889253f4` |
| 218 | T282 | `[1^13,2,0^6]` | 1 -> 549 | one term naming `X(T282:1,1,1,1,1,1,1,1,1,1,1,1,1,2)` | `96612624fb1ff15f` -> `7f07d09fd3287299` |

(The JSON gives the full sha256 of each row before and after.) In the new file no row names a placeholder master; the 8 placeholder
records `X(T...:...)` stay declared among the 289 masters, as in rc8 [measured].

**The 8 corner rows** (192 T266, 195 T267, 201 T270, 203 T271, 205 T273, 207 T275, 209 T276, 218 T282): each is the exact reduction of
the corner terminal to the catalogue's masters, known through eps^0 on its own, except row 207 (T275), known through eps^-1 on its
own: at eps^0 the bare row needs lower-sector master orders that are artifacts of the symmetry relation R170 and cancel in a full
entry that reads the row [read: the provenance]. The eight rows are byte for byte those of the sixth file of the series of corner
catalogues (sha256 `e2404084e6a402c6f2c027f7e3d5edb0ad11778aa3b315f6d5260f5f6b09131c`), notes included [measured: compared row by
row]; that file was never released (every published tree holds rc7 or rc8) [inferred]; none of the rows carries a closing clause
[measured].

## 2. Against the published rc7 file (6f642517 -> 652a3af5), in one step

For a tree that holds the published catalogue (every tree up to sw2m). The header field data_version changes (`ggppss-5L-v4-rc7` ->
`ggppss-5L-v4-rc8`); 14 master records change, 275 are byte-identical; the same 8 terminal rows change, with the same old and new rows
as in section 1 (rc7's 232 rows are rc8's, byte for byte) [measured]:

| master | known_through | orders added | orders whose text changes |
|---|---|---|---|
| `ggppss_int(6)` | 4 -> 5 | 5 | - |
| `ggppss_int(8)` | 6 -> 7 | 7 | - |
| `ggppss_int(11)` | 6 -> 7 | 7 | - |
| `ggppss_int(17)` | 5 -> 6 | 6 | - |
| `ggppss_int(38)` | 6 -> 7 | 7 | - |
| `ggppss_int(40)` | unchanged | - | 6 |
| `ggppss_int(41)` | 5 -> 6 | 6 | - |
| `ggppss_int(43)` | unchanged | - | 4 |
| `ggppss_int(47)` | 6 -> 7 | 7 | - |
| `ggppss_int(50)` | 5 -> 6 | 6 | - |
| `ggppss_int(52)` | unchanged | - | 3 |
| `ggppss_int(72)` | unchanged | - | 4 |
| `ggppss_int(80)` | unchanged | - | 3 |
| `ggppss_int(249)` | unchanged | - | 3 |

These 14 records are sw2n's declared change, byte for byte [measured]: 8 orders of box 47 added, each one order beyond its master's
old depth, and 6 dependent orders whose references to them are substituted. Their values and derivations are in sw2n's release
(`vk5l-s12349d-r3c1-sw2n-declared-change.tsv`, `vk5l-s12349d-r3c1-sw2n-catalogue.diff`,
`vk5l-s12349d-r3c1-sw2n-derivation-record.md`).

## 3. Provenance and routes

`vk5l-s12349d-r3c1-sw2o-catalogue-provenance.md` records how the file was built from the earlier corner catalogues and the exact
checks of the rows it changes [read: the provenance]. `vk5l-s12349d-r3c1-sw2o-routes.20261212T104034Z.tsv` is the dated routes list
issued with the file. Both are given as issued, byte for byte.

## 4. How the difference was measured

Our own reader of the three files (6f642517, e6e811f0, 652a3af5), independent of the file's producer, compared the headers, every
master record and every terminal row as parsed JSON, recomputed each row's sha256 (no changed row carries a closing clause), and
checked that the 14 master records equal sw2n's declared change; 10 of 10 checks pass [measured]. The full difference of the bytes is
not given as a diff: the new rows are large (the new file is 30,776,999 bytes), and the file itself is in the release.

Within the series of this dataset: vk5l-s12349d-r3c1-sw2m -> vk5l-s12349d-r3c1-sw2o (this release) replaces 6f642517 by 652a3af5;
vk5l-s12349d-r3c1-sw2m -> vk5l-s12349d-r3c1-sw2n replaced 6f642517 by e6e811f0.

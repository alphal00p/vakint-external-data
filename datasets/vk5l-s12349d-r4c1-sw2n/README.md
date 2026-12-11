# Dataset vk5l-s12349d-r4c1-sw2n: master catalogue rc8 of vk5l-s12349d-r4c1

The stored sweep data of `vk5l-s12349d-r4c1-sw2m` (release `data-5l-vk5l-s12349d-r4c1-sw2m`), byte for byte: no row is added, changed or closed. ONE file of the p library `p-library-1-5` is replaced: its master catalogue `p-master-catalogue.json`, data version `ggppss-5L-v4-rc7` -> `ggppss-5L-v4-rc8` (sha256 `6f6425171b78a8e1401472e2f919eb597f4eb8c10e0dbeda5df6c8e6c9a42d3b`, 6,834,675 bytes -> `e6e811f03802f751d6657e3a1ed370af6d7eec3adcb0fc8d6fa3aa574c9f56c8`, 6,842,502 bytes; the same file in both keyings). From sw2n on, the trees named `vk5l-s12349d-r3c1` and `vk5l-s12349d-r4c1` carry catalogue revision rc8. Every other file of the library is unchanged. The library's identity (`P_PACKAGE_REVISION=vk5l-s12349d-r4`) does not name the catalogue, so the rows stay bound to it. The same change is published, bound to the r3c1 library, as `vk5l-s12349d-r3c1-sw2n` (release `data-5l-vk5l-s12349d-r3c1-sw2n`).

This directory holds `INDEX.json` (schema `vakint.external-data.sweep-data-replacement.v1`: the published states the release can be
installed from, `vk5l-s12349d-r4c1-sw2m`, `vk5l-s12349d-r4c1-sw2l`, `vk5l-s12349d-r4c1-sw2k`, `vk5l-s12349d-r4c1-sw2j`, `vk5l-s12349d-r4c1-sw2i`, `vk5l-s12349d-r4c1-sw2h`, `vk5l-s12349d-r4c1-sw2g`, `vk5l-s12349d-r4c1-sw2f`, `vk5l-s12349d-r4c1-sw2e`, `vk5l-s12349d-r4c1-sw2d`, `vk5l-s12349d-r4c1-sw2c`, `vk5l-s12349d-r4c1-sw2b`, `vk5l-s12349d-r4c1-sw2a`, `vk5l-s12349d-r4c1-sw1` and `vk5l-s12349d-r4c1` (the bare dataset); the records of every file of the new state; and, in `replaced_library_files`, the one library file the
release replaces, with its old and new record), `p_integral-manifest.json` (the new area manifest), `SHA256SUMS` (the release
assets), `declared-change.tsv` and `declared-change.txt` (the declared change), `catalogue.diff` (the full diff of the catalogue),
`derivation-record.md` (the derivations of the eight orders), `unblocked-entries.tsv` (the 70 entries they complete),
`hard-rows.tsv`, `closures.tsv` and `composed-checks.tsv` (sw2m's, byte for byte).

**Applying this release changes your pins.** The library's content digest `p_library_sha256` (the second team's definition) moves from `826e3ca15e2e601b1e183c33df704782114cca93b53753459575a10bb0cf463a` to `68baaed65d74ea451b003c5d94240c3673d49d9b2fa791672cbad8b3ff7e53ca`, since one library file changes; vakint's catalogue content digest is the catalogue file's sha256, `e6e811f03802f751d6657e3a1ed370af6d7eec3adcb0fc8d6fa3aa574c9f56c8`. The data digest changes too: the root manifest sha256 becomes `d200af705f2f7d424d5437488adbd2258df741e67ddc5e65d9015176281828e9` (was `0b9ebe3699282f2e2627273cbe0833554b4dfa35f5b03f36afc4986b61f72945`), the area manifest sha256 `b354ab71d1ecc3110dc3980ff33b7234b6903cff5485ef90b22909f02277a061` (was `9d7f3e634b8dea2fd70c6980bfaaf75fdf9d94240f4bd8597651794d112682c9`); the sweep data's `INDEX.json` stays `3dffa0f2e68852a1339bcabf827765822b90dcdf5ee1209f3cc2399e2edcd0c8`. Point the program's p-library path (in vakint: `Vakint::load_p_library_directory`) at `<new directory>/p_integral/p-library-1-5`. The old directory stays as it was, so jobs still reading it are not disturbed.

## The change
Declared in `vk5l-s12349d-r4c1-sw2n-declared-change.tsv` (one row per change; the short text `vk5l-s12349d-r4c1-sw2n-declared-change.txt`) and given in full as the unified diff `vk5l-s12349d-r4c1-sw2n-catalogue.diff`, which applied to the old file gives the new one byte for byte. Nothing else in the file changes:

- 8 orders are added, each one order beyond its master's published depth (the master's `known_through` moves by one): the four factorised orders int6@5, int8@7, int11@7, int17@6 (each master a product of two lower-loop propagator integrals; derived on 2026-12-07 and again, by a second derivation with its own code, for this release, and evaluated a third time, numerically, without a reduction program or master table, equal to 35 digits) and the four two-loop kite orders int38@7, int41@6, int47@7, int50@6 (two exact derivations that agree symbolically, and a third, numerical evaluation that uses neither, equal to 35 digits). `intN@k` is the eps^k coefficient of the master int[N] of arXiv:2104.08272 (catalogue symbol `ggppss_int_N`).
- In the 6 dependent orders that named them (int40@6, int43@4, int52@3, int72@4, int80@3, int249@3), each reference `UNKNOWN(ggppss_int_N,k)` to one of the eight is replaced by the added value in parentheses, every other byte unchanged (9 references; the 6 orders stay dependent on other unknown orders).
- `data_version` `ggppss-5L-v4-rc7` -> `ggppss-5L-v4-rc8`.

The derivation of each value by both routes, and its third, numerical evaluation: `vk5l-s12349d-r4c1-sw2n-derivation-record.md`. `masters/original/` and `masters/MANIFEST.json` of the library stay as published: `masters/original` holds a reference copy of the published source, not read for values, which does not carry the eight orders.

## What it completes
The 70 held entries of box 47 (62 packages) needed, at eps^0, one combination U47 of the eight orders, times a rational factor lambda_e per entry. With rc8 their package values name no unknown order: each eps^0 coefficient is the part known before plus lambda_e x U47, and every pole coefficient is unchanged (measured on all 62 packages, and on the full record of one entry, with the r3c1 library: the entries are of that keying; the catalogue is the same file in both) [read: the derivation record and the measurements of the preparatory run]. `vk5l-s12349d-r4c1-sw2n-unblocked-entries.tsv` lists the entries with lambda_e.

## Entries that rc7 already completed
### sw2n master catalogue: values of the old completed entries are unchanged

Written 2026-12-10T22:08Z (UTC clock).

The sentence measured: "an entry completed under the old catalogue without a named unknown reads none of the changed orders,
so its value is unchanged." This statement reports the second half, the value, as measured. It does not report which orders an
evaluation reads (see the last limit).

- Published catalogue (p-master-catalogue.json): sha256 6f6425171b78a8e1401472e2f919eb597f4eb8c10e0dbeda5df6c8e6c9a42d3b,
  data_version ggppss-5L-v4-rc7.
- New catalogue (sw2n): sha256 e6e811f03802f751d6657e3a1ed370af6d7eec3adcb0fc8d6fa3aa574c9f56c8, data_version ggppss-5L-v4-rc8.
- Binary: one vakint test binary for every evaluation, sha256 35f73a72e8f614cefa527c55d3e6172f1e0db82a28d734b1a58d8ade09aeda4a,
  built from gammaloop commit b517a9f76c1fb3ec8f452f517b718fe42a02c4ac.

Labels: [measured] = measured with that binary on those two catalogues; [read] = taken from an earlier record, with its source.

#### 1. Scope (counts)

- 15 of the 23 five-loop record texts we hold. Each of the 15 completed under the published catalogue with no named unknown
  master order, on both keyings [measured].
- The other 8 are out of scope: Q:0, Q:25, Q:13, Q:43, Q:115, q:876, Q:1291 and Q:4. Each already names an unknown master order
  under the published catalogue [read: earlier replays at the same commit in the same read shape]. Q:1291 and Q:4 were measured
  again here as controls (section 3).
- Entries whose record text we do not hold are not covered.
- The 15 by family: Q 9, c 3, q 3.
- The 15 by box: 70 (9), 73 (1), 75 (4), 79 (1).
- Keyings: r3c1 and r4c1.
- Evaluations: 60 [measured] (15 entries x 2 catalogues x 2 keyings). All 60 are values with no UNKNOWN symbol.

#### 2. Result [measured]

Under the new catalogue, the value of each of the 15 entries is byte-identical to its value under the published catalogue.
"Byte-identical" means the same sha256 of the whole result text, through eps^0.

- r3c1: 15 identical of 15.
- r4c1: 15 identical of 15.
- Each value is also identical between r3c1 and r4c1. Each entry therefore has one value sha256 for all four of its evaluations:

| entry | box | value sha256 (one value: published and new catalogue, r3c1 and r4c1) |
|---|---|---|
| q:53 | 70 | 917d1f6b11c62a1bdc7734317909157abf59ad7a413a9881555b2ba67f01cd59 |
| c:53 | 70 | 8891eb3c9d05fd9b619c8b5d5c884437ad4e0563be089e9cc17226742b9e22e4 |
| q:1211 | 70 | 9061cc21350d62a281577cd475873515fe3376092ff70df007b9fafc26161bf1 |
| Q:1883 | 70 | 6cd066823d725bc41c3bf9377a6410d2e134f27665a79cae5a4f7ade2760b1fb |
| Q:1887 | 70 | 928e294f7c4b95c0812c21821e5e0aa581a1a3ee1867b658380f07dc7e8bb091 |
| Q:2050 | 70 | bede69acc610852ca0060aa9123c4c0a9004680d208e4d9a6ce3eb5ebaa89475 |
| Q:3642 | 70 | 005ef2ee80a492526bfc5b876af388ececdf1e97cdf8a598f99dcc22d47e1cd4 |
| Q:3648 | 70 | 423dcbc06ed542bb5cce700c7a772f01ea7697827f08e28caf0e1631860cd84e |
| Q:16 | 70 | d80e2b4fe92c0e68776a6b7e0ff8d36a4c65f60db0180580fe963cf75b509cb9 |
| Q:41 | 73 | ac7d3cb552f1682c7b6fc5b15c90db1ff29c73876f60361b4fc48860f38de18d |
| Q:1268 | 79 | 1772fdf77d86d5ea001bfc92b8abe377025114903545eedff00509cef603f20e |
| c:877 | 75 | 7b1b587149861d8e85155486b84efe7709dcae84891f9a3dfb1c985391955adf |
| Q:4851 | 75 | 2159002bce885a65e1cb2e583fcd1802c575c35e8393dc6c5538e82a152be4fc |
| q:878 | 75 | 5cc931a68b48f22f7ed4c1c053d4d69ad6351afafd752b97be73b99da224bb3c |
| c:875 | 75 | 0ac4bbb2cc30955fd689a92e6f18ca90737f47c25372fc21a3a2880236b791b7 |

#### 3. Controls [measured]

- **The comparison sees a change where there is one: Q:1291, box 47.**
  - Of the 70 box-47 entries, it is the only one whose record text we hold [read].
  - Published catalogue: a typed refusal that names the eight added master orders.
  - New catalogue: a value through eps^0 with no unknown, sha256 1bcdab56b6df30b7df6ff97c50c585e5f0e9b4793ef7e8f89f224e263235d670.
  - The same on both keyings.
- **Q:4, box 46, run with unknown master coefficients kept as symbols.**
  - It names 47 unknown orders under the published catalogue [read].
  - Its value changes from the published to the new catalogue, at eps^0 only (r3c1).
- **A repeated evaluation does not change.**
  - Q:1291's new-catalogue evaluation, run again on the same tree, gives one byte-identical result.
  - So do runs at 1, 2 and 5 threads.

#### 4. Method

- **Inputs:** the same binary, the same record text and the same package input for every evaluation.
- **Trees:** one tree per catalogue and keying.
  - The published tree; every file listed in its manifests was checked.
  - A copy that differs only in the catalogue file and the two manifests of the new stage.
- **Catalogue setting:** no catalogue variable is set. vakint reads the catalogue from the library, as the records' reader does. After loading, it reports the catalogue digest given above.
- **Environment:** the other team's read environment for these records (its note of 2026-12-06): strict evaluation, RustRed reduction, sweep data from the tree.
- **Comparison:** sha256 of the whole result text.

#### 5. Limits

- **Harness, not production.** The evaluations ran in vakint's own test harness, compiled from gammaloop commit b517a9f76c.
  - Two test-only modules were added to that source (the record harness and a load check), each registered by one
    `#[cfg(test)] mod` line; nothing else differs from the commit [measured].
  - They used the read shape of the other team's records, not the other team's production binary.
- **Coverage:** n = 15 of the 23 record texts we hold.
  - The other 8 named an unknown under the published catalogue and are out of scope.
  - Entries whose record text we do not hold are not covered.
- **Depth:** each value runs from its leading pole through eps^0. Nothing beyond eps^0 was evaluated.
- **The preparation's statement [read], not re-measured here.** On the 70 box-47 entries, the preparation of the new catalogue measured at package level that:
  - the pole parts are unchanged exactly;
  - eps^0 equals the published-catalogue text with the eight added orders replaced by their values.
- **Two further measurements are not part of this statement.** One asks whether a value depends on the eight added numbers; the other asks whether an entry reads one of the 14 changed texts. Both were still running when this statement was written.

## Rows
Every row is `vk5l-s12349d-r4c1-sw2m`'s, byte for byte; `vk5l-s12349d-r4c1-sw2n-hard-rows.tsv`, `vk5l-s12349d-r4c1-sw2n-composed-checks.tsv` and `vk5l-s12349d-r4c1-sw2n-closures.tsv` are sw2m's files, byte for byte, under this revision's names. The rows are described in sw2m's dataset README and release notes, with two corrections. (i) For sw2m's two box-77 rows, the two routes run the same engine build on the same tables below the top, those of r4c1, except that the stored row of s18, which route 1 substitutes, was walked by another build on a candidate library whose tables equal r4c1's in every class but four, none of them T276's. (ii) The rows published up to sw2l that need a vakint commit beyond 2729a848 (the second team's pin) for strict mode are listed in the table `STRICT-ROWS-20261210.tsv` given to the second team (sha256 `cc662a89b0e859ef94bc9abc797deb14249e426fda5b56790592392a084b61d8`); that table is not among the assets of any release nor in the repository. sw2m's two rows, `[1^14,0^4,-1,0]` and `[1^14,0^3,-1,0^2]` of box 77, need vakint b517a9f76c1fb3ec8f452f517b718fe42a02c4ac, which holds commit 6b0f926a5baf1af88d53f9d5c986b0b3b2c059f0 (degree bound 512).

**Add-only series.** A row, once released, never changes, except that a row may be CLOSED once (declared in the list and in the closures file of the stage that closes it); a library file changes only by a declared replacement, as here. Each later stage is a superset of this one and carries the rc8 catalogue; each is installed as its OWN directory; an installed directory is never edited.

## The library alone
For a program that reads the library without the sweep data: `vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst`, 4,129,157,500 bytes, sha256 `f69dd9a4396e8ba0b3287ebb8ae83d2582f9dfe6da675e98fb452f418b61a03c`, ONE zstd frame. A release asset must stay below 2 GiB, so the file is published as 3 byte parts of at most 1,900,000,000 bytes (byte splits of the one file, not separate archives); `SHA256SUMS` names the WHOLE file, `vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst.parts.txt` lists the parts:

| asset | bytes | sha256 |
|---|---:|---|
| `vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst.part-000` | 1,900,000,000 | `4be2b22fed728a166315d781540387e554389508d51489cec619030890199c4b` |
| `vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst.part-001` | 1,900,000,000 | `9b95a51dc4ac701f4d788a0691deb7773c820a54f0a51f55173bcc4deefeda05` |
| `vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst.part-002` | 329,157,500 | `b6512a05e3955c0ee7e3b2111dfd34b6e6c1af4aaa41186d72d701fb8b9a5bd0` |
| `vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst.parts.txt` | 1,037 | `2e1d489fcb286ff457c91fcf20d639d65d0d72fa28929017e7d1f279671bf101` |

Rebuild it, check it and unpack it (the one command after the download):

```sh
gh release download data-5l-vk5l-s12349d-r4c1-sw2n --repo alphal00p/vakint-external-data --dir lib --pattern 'vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst.part-*' --pattern SHA256SUMS
cd lib && cat vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst.part-* > vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst && sha256sum -c --ignore-missing SHA256SUMS && tar --zstd -xf vk5l-s12349d-r4c1-sw2n-p-library-1-5.tar.zst
```

It unpacks to `p-library-1-5/` (the library of `vk5l-s12349d-r4c1` with the rc8 catalogue) and `manifest.json` (the bare area manifest of `vk5l-s12349d-r4c1` with only the catalogue's record replaced). `tar --zstd` needs zstd on the PATH.

## How it was checked
- The declared change, read by our own reader of the two catalogue files: data_version rc7 -> rc8, 8 known_through marks moving by one, 8 orders added (each the order after its master's old known_through), 6 texts substituted (each the old text with each UNKNOWN of the eight replaced by "(" + the added text + ")", byte for byte), the 232 terminals and every other field equal, and the new file naming no known or added order as UNKNOWN; its table equals the preparatory run's draft of `vk5l-s12349d-r4c1-sw2n-declared-change.tsv` byte for byte, and `patch` with `vk5l-s12349d-r4c1-sw2n-catalogue.diff` on the old file gives the new one byte for byte [measured].
- The values of the eight orders: two derivations and a third, numerical evaluation for each (the record `vk5l-s12349d-r4c1-sw2n-derivation-record.md`) [read: the derivation record].
- `p_library_sha256` of the library with the rc8 catalogue: `68baaed65d74ea451b003c5d94240c3673d49d9b2fa791672cbad8b3ff7e53ca`, by two implementations of the definition (the second team's and our own), on the library unpacked from the tarball and on both installed test trees; the preparatory run measured the same value on its candidate [measured].
- The library loaded as the second team's binary loads it (`Vakint::new`, then `load_p_library_directory`, no catalogue variable), with three test builds of vakint (2729a84885, the second team's pin; eabfbd90c3, the pin with the T277 fix; b517a9f76c, the tip), in both keyings, from the installed test tree (with the stored sweep data required: vakint checked every sweep file against the area manifest) and from the library unpacked from the tarball alone: every run loads, the engine's catalogue is `ggppss-5L-v4-rc8` with content digest `e6e811f03802f751d6657e3a1ed370af6d7eec3adcb0fc8d6fa3aa574c9f56c8`, 289 masters and 232 terminals, and the 15 orders read back (the eight added, the six substituted and int6@4) equal the outputs of the preparatory run line for line [measured].
- Install tests from the staged assets with the three commands of the section Install: from a published `vk5l-s12349d-r4c1` directory in the state `vk5l-s12349d-r4c1-sw1`, install rc 0 in 51 s (6,945 library files hard-linked from the base), and from an installed `vk5l-s12349d-r4c1-sw2m` tree rc 0 in 57 s (6,945 hard-linked); in both the printed root manifest sha256 is the release's; a second install into the same directory is refused; no file or directory of the new one is writable; all 7,079 library and sweep-data files its area manifest lists were re-hashed and match, none unlisted or absent; of the 6,946 library files every one is the base's except the catalogue, which is this release's file; the bases are unchanged [measured]. The OLD installer (the one sw2a to sw2m shipped) on this release's archive, from the published directory and from an installed sw2m tree: rc 1 before writing anything ("refused, nothing written: library file p-master-catalogue.json differs"), so no tree with the new manifests and the old catalogue can arise [measured]. The library of the installed tree equals the one the tarball unpacks, file for file [measured].
- Against sw2m's published archive, member by member: 202 members identical (every sweep file among them); different: `INDEX.json`, `README.txt`, `install_sweep_data.py`, `overlay/manifest.json`, `overlay/p_integral/manifest.json`; added: the catalogue (= the rc8 file); none removed. The per-row list, the composed checks and the closures file are sw2m's published assets byte for byte [measured].
- With the tools change, the repository's three checks pass on its tree: `tools/data.py validate`, `tools/sweep_data.py datasets` and the 407 unit tests (14 of them new) [measured]. The tools change: `tools/sweep_data.py` accepts a release that DECLARES a replaced library file (`replaced_library_files` in `INDEX.json`, schema `vakint.external-data.sweep-data-replacement.v1`: old and new record; every other library file, and every library entry's directory, schema, scope and identity, the same in every base and the new state) and the stage after such a release, which declares the same file again; it refuses an undeclared library change, a declared file recorded otherwise than the area manifest lists it, and a base whose file is neither the old nor the new one [measured: its tests].
- The commands of `README.txt` as written, on the staged assets and the installed test tree: r3c1: `check` rc 0 in 50 min; r3c1: `sha256sum` of the installed catalogue rc 0, the rc8 sha256: True; r3c1: `replaced` from the installed sw2m tree rc 0; r3c1: `patch -o rc8.json` on the installed sw2m catalogue rc 0, the rc8 sha256: True; r3c1: the library-alone line (reassembly from 3 parts, `sha256sum -c` of the whole file OK: True, unpack) rc 0, the unpacked library equal to the tarball check's unpack: True; r4c1: `check` rc 0 in 50 min; r4c1: `sha256sum` of the installed catalogue rc 0, the rc8 sha256: True; r4c1: `replaced` from the installed sw2m tree rc 0; r4c1: `patch -o rc8.json` on the installed sw2m catalogue rc 0, the rc8 sha256: True; r4c1: the library-alone line (reassembly from 3 parts, `sha256sum -c` of the whole file OK: True, unpack) rc 0, the unpacked library equal to the tarball check's unpack: True [measured].

## Known limits
The six dependent orders (int40@6, int43@4, int52@3, int72@4, int80@3, int249@3) still name other unknown orders, as before; rc8 adds the eight orders and makes no other unknown order known. Its complete change is the 24 rows of `vk5l-s12349d-r4c1-sw2n-declared-change.tsv` (the file's old and new digest, the data_version, 8 known_through marks moving by one, the 8 added orders and the 6 substituted texts) [measured: our reader of the two catalogue files]. `masters/original` is a reference copy of the published source and does not carry them (above). The library tarball is 4,129,157,500 bytes in 3 parts and needs zstd. From a base with the published rc7 catalogue, the installers of sw2a to sw2m refuse this release (above): use this archive's. The rows' known limits are sw2m's, unchanged: its release notes, section Known limits, with the corrections (i) and (ii) under Rows. Our installed trees of each stage are on the cluster storage, read-only, at `/storage/research/itp_localunitaritydata/vhirschi/p_integral/release/vk5l-s12349d-<keying>-<stage>` as the cluster's nodes mount it (`/shared/itp_localunitaritydata/vhirschi/p_integral/release/vk5l-s12349d-<keying>-<stage>` as our login host mounts it); the library tarball of this stage, reassembled from the served parts and re-hashed after placement, lies read-only beside its installed tree, at `/storage/research/itp_localunitaritydata/vhirschi/p_integral/release/vk5l-s12349d-<keying>-sw2n-p-library-1-5.tar.zst` (`/shared/itp_localunitaritydata/vhirschi/p_integral/release/vk5l-s12349d-<keying>-sw2n-p-library-1-5.tar.zst`).

## Install
```sh
gh release download data-5l-vk5l-s12349d-r4c1-sw2n --repo alphal00p/vakint-external-data --dir sw2n --pattern '*sweep-data.tar.gz' --pattern SHA256SUMS --pattern README.txt
cd sw2n && sha256sum -c --ignore-missing SHA256SUMS && tar -xzf vk5l-s12349d-r4c1-sw2n-sweep-data.tar.gz
python3 -I vk5l-s12349d-r4c1-sw2n/install_sweep_data.py <directory you use now> <new directory>
```

`<directory you use now>` is any revision directory of `vk5l-s12349d-r4c1` (bare, with `vk5l-s12349d-r4c1-sw1` applied, or installed from an earlier stage,
up to sw2m). Its library is checked file by file (sha256 and size) against this release's area manifest, except
`p-master-catalogue.json`, which must be the published rc7 file (`6f6425171b78a8e1401472e2f919eb597f4eb8c10e0dbeda5df6c8e6c9a42d3b`) or already this release's; the catalogue is never taken
from the base but written from this release. The tool refuses before writing anything if any file differs. The other library files
are hard-linked into the new directory where the base file is read-only (no write bit); they are copied where the base file is
writable, with `--copy`, across file systems, or where the system refuses the link. The new directory receives this release's two
manifests, its sweep data and the new catalogue, is made read-only (directories r-x, files r--) and appears in one rename. The tool
prints the new root manifest's sha256, `d200af705f2f7d424d5437488adbd2258df741e67ddc5e65d9015176281828e9`. Nothing existing is written. Use THIS archive's
`install_sweep_data.py`. From a base that holds the published rc7 catalogue, the installers of the earlier stages refuse this
release before writing anything [measured: from the published directory and from an installed sw2m tree, both keyings]. From a
tree that already holds this release, an earlier installer passes its base check, builds a partial directory, stops with an
error on the read-only catalogue, removes the partial directory and exits 1: nothing is left and the base is unchanged [measured
once by the independent check, from a read-only base]. `README.txt` states the refusal without this scope.

Vakint reads the catalogue of the library it loads (`p-master-catalogue.json`) unless `VAKINT_P_MASTER_CATALOGUE` names another
file. It reads the sweep data only while its tangent-field sweep is on (`VakintSettings::rustred_p_sweep`: policy `WhenRefused` or
`Always`; `data` `FromExternalData`, the default, which checks every file of the sweep data against the area manifest).

## Validating an installed tree
Check out the repository at this release's tag (its tools know a declared replacement of a library file), then, from the
checkout's top directory, with `<tree>` the installed directory:

```sh
git clone https://github.com/alphal00p/vakint-external-data && cd vakint-external-data && git checkout data-5l-vk5l-s12349d-r4c1-sw2n
python3 tools/sweep_data.py check <tree>/p_integral/p-sweep-1-5 --declared datasets/vk5l-s12349d-r4c1-sw2n/hard-rows.tsv --closures datasets/vk5l-s12349d-r4c1-sw2n/closures.tsv
sha256sum <tree>/p_integral/p-library-1-5/p-master-catalogue.json
python3 tools/sweep_data.py replaced <vk5l-s12349d-r4c1-sw2m tree>/p_integral/p-sweep-1-5 <tree>/p_integral/p-sweep-1-5 --stage sw2n --declared datasets/vk5l-s12349d-r4c1-sw2n/hard-rows.tsv --closures datasets/vk5l-s12349d-r4c1-sw2n/closures.tsv --previous datasets/vk5l-s12349d-r4c1-sw2m/hard-rows.tsv --previous-closures datasets/vk5l-s12349d-r4c1-sw2m/closures.tsv
patch -o rc8.json <vk5l-s12349d-r4c1-sw2m tree>/p_integral/p-library-1-5/p-master-catalogue.json datasets/vk5l-s12349d-r4c1-sw2n/catalogue.diff && sha256sum rc8.json
```

`check` checks the sweep data (as for sw2m); the second command must print `e6e811f03802f751d6657e3a1ed370af6d7eec3adcb0fc8d6fa3aa574c9f56c8`; `replaced` checks that every row of the older
tree is in the newer one byte-identical; the last gives the rc8 file from the old one (`datasets/vk5l-s12349d-r4c1-sw2n/catalogue.diff` is the asset
`vk5l-s12349d-r4c1-sw2n-catalogue.diff`) and must print the same sha256. The tools use the `blake3` Python package or `b3sum` when present: then
`check` takes about 40 to 75 minutes, depending on the host's load, and `replaced` about 2 to 5 minutes on one core; without them a
slower built-in BLAKE3. vakint itself checks every file of the sweep data against the area manifest and needs no checkout.

Learns: unchanged; use those of `data-5l-vk5l-s12349d-r4c1-sw2d` (its complete manifest, 104 archives).

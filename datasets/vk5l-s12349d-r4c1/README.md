# Dataset vk5l-s12349d-r4c1: the 1L-5L p library, package revision vk5l-s12349d-r4

The RustRed p library `p-library-1-5` (scope 1-5 loops, schema `rustred.p-owner-library.v1`), package revision
`vk5l-s12349d-r4`, for release v0.4.0 of this repository. Its identity (`library.json`, `p_integral/manifest.json`):

    p-library:scope=1-5:P_OWNER_LIBRARY_SEMANTICS=rustred-p-owner-library-2026-11-05,P_CLASS_KEY_VERSION=1,P_CENSUS_VERSION=2,P_PRESENTATION_VERSION=4,P_FAMILIES_VERSION=1,P_GAMMA_TAG_VERSION=1,P_GAMMA_TAG_MAX_M=8,P_GAMMA_TAG_WIDTH=16,P_INSERTION_KERNEL_VERSION=1,P_CARPET_KERNEL_VERSION=1,P_TRIANGLE_TEMPLATE_VERSION=1,P_DIAMOND_TEMPLATE_VERSION=1,P_SCHEME_TEMPLATE_VERSION=5,P_CUSTOM_OWNER_VERSION=2,P_LIBRARY_SCHEMA=rustred.p-owner-library.v1,P_FAMILIES_SCHEMA=rustred.p-families.v1,P_BASIS_LAYER_SCHEMA=rustred.p-basis-layer.v1,P_TOPOLOGY_VERSION=1,P_FAMILIES_5L_VERSION=1,P_PACKAGE_REVISION=vk5l-s12349d-r4

It differs from [`vk5l-s12349d-r3c1`](../vk5l-s12349d-r3c1/README.md) only in the rule tables of 7 custom owners,
regenerated with the key order `eps_third` (for sectors with an eps-shifted line: the eps line is lowered only by raising
dots, never by raising numerators), and in the package revision of the identity. Terminals, masters, the master catalogue
(the corrected catalogue of r3c1) and all other library files are byte-identical to r3c1's, and every value is unchanged.
Reductions through the new tables onto the masters were checked value-equal to r3c1's on sample rows and keys.

Why: the new tables lower an eps-shifted line only by raising dots, and the reductions through these owners get much cheaper (operations of RustRed's walk, r3c1 -> r4, measured on the released tables): box p55's probe 714,473,465 -> 140,166,803 (-80.4 %; peak slots 8,430,135 -> 3,293,732, -60.9 %; peak memory with r4 22.4 GiB); its sibling sC 55,830,919 -> 18,141,961 (-67.5 %; peak slots 1,180,732 -> 548,800, -53.5 %); box p46's probe 755,333,280 -> 527,156,835 (-30.2 %; peak slots 7,358,239 -> 7,358,239); the six-loop T241 walks L6d1 4,161,027,376 -> 2,069,129,761 (-50.3 %) and L6d5 6,593,552,301 -> 2,597,703,287 (-60.6 %), whose peak memory went from 198.6 and 281.9 GiB (r3c1 runs without trace spill) to 106.9 and 138.6 GiB (r4 runs with trace spill). Light keys: vakint's five-loop eps-bubble test suite (13 tests of light keys that sit directly inside the regenerated four-loop owners) passes with the same 120-row result table on both libraries and costs no more with r4 (side by side: 362.5 -> 358.2 s user at 4 threads, -1.2 %). A first r4 candidate cost about 13 % more on this suite: the seed schedule its T059e table was generated with handed light keys down to many dotted children; T059e's table was regenerated with another seed schedule (certified, simplified to 378 rules, 0.72 MB instead of 28.4 MB), which removed that cost and kept the gains on heavy walks.

Install `vk5l-s12349d-r4c1` and `vk5l-s12349d-r4c1-sw1` in ONE step, before the first run on the new library. Next to the r3-keyed sweep data of `vk5l-s12349d-r3c1-sw1` the r4 library makes vakint ignore every stored row and the stored T266 result, with only a note on stderr: the values stay right, but every terminal goes through the tables again (measured: the five-loop row request of the install check, read 125 s -> 231 s).

The identity of a library holds no digest of its rule tables. Before the first run on `vk5l-s12349d-r4c1`, delete everything written under the `vk5l-s12349d-r4` identity by a pre-release copy of the library: RustRed step caches and persistent recipe caches, RustRed resume states (`RUSTRED_RESUME_DIR`) and vakint's p checkpoints (`p_checkpoint_dir`); all of them are keyed by the identity without a digest of the tables. What was written under `vk5l-s12349d-r3` is kept apart by the identity and needs nothing.

For a program that pins the library, three pins change together: `p_library_sha256` (the content digest of the library directory: sha256 over every file, path and size framed, directories depth first in name order) becomes `826e3ca15e2e601b1e183c33df704782114cca93b53753459575a10bb0cf463a` (was `3ac863db73a414035d5a190c827e88370e43bc159cf29f2abc8ae23cc590ecc1`), the library path becomes `<new revision directory>/p_integral/p-library-1-5`, and the node-class files carry a new `# library:` line (they are re-issued for r4).

## Changed owners

| node (family) | file | bytes in r3c1 | bytes here | sha256 here |
|---|---|---|---|---|
| T059 (T059e) | `owners/L4T08-5fd718a9ad067512.rrbin` | 714,416 | 718,711 | `04f45c9ce4da5b49...` |
| T060 (T060e) | `owners/L4T08-6651a2719a953073.rrbin` | 751,062 | 3,827,433 | `6827a3d0e32d0839...` |
| T061 (T061e) | `owners/L4T08-3763c62b552a6eaf.rrbin` | 1,444,214 | 1,650,520 | `7a9c72301dee4556...` |
| T063 (T063e) | `owners/L4T08-a3fcfbce10ae31d3.rrbin` | 1,477,402 | 2,268,464 | `601624f32d75c313...` |
| T064 (T064e) | `owners/L4T08-930fc7c9201922f7.rrbin` | 23,842,068 | 19,985,429 | `ccae8870209ddac7...` |
| T065 (T065e) | `owners/L4T08-b1e732c9c4caf551.rrbin` | 18,854,642 | 1,360,118 | `7a62416608c1e06e...` |
| T108 (T108p4) | `owners/L4T09-b0a8dd0dd96d5d09.rrbin` | 1,128,637,337 | 928,853 | `853da8cad03630e1...` |

Besides these only `library.json` differs (the owners' payload sizes and the revision): sha256 `b1518b44b342d44529bb2e3f14c8ac19d7394025acf808b00b07517198544621`.

## Content

- 6,946 files, 8,973,900,776 bytes; owner payloads (`owners/`): 279 files, 3,704,244,761 bytes.
- Area manifest `p_integral/manifest.json` (copy: `p_integral-manifest.json`): sha256 `f399bd1e8f2e7b5914a2c6699bb0638ca65a08bd09bd4ed890c5037ac02742bf`, 1,671,687 bytes.
- Root manifest `manifest.json` (v0.4.0, only the key `p_integral` differs from this repository's): sha256 `834d6dbe1a20d960137d08fe317ec886683fe6c3fe1e558553e0c576d3503e19`.
- Master catalogue (`p-master-catalogue.json`, copy here): sha256 `6f6425171b78a8e1401472e2f919eb597f4eb8c10e0dbeda5df6c8e6c9a42d3b` (unchanged from r3c1).

## Archive

One tar.gz stream `vk5l-s12349d-r4c1.tar.gz` (4,326,963,898 bytes, sha256 `f6be39a34048d2e581a924087574f87499c0f0aa69d45081bf4b2910ffb4c03c`) in
3 parts, assets of the release `data-5l-vk5l-s12349d-r4c1`:

- `vk5l-s12349d-r4c1.tar.gz.part-000`: 1,900,000,000 bytes, sha256 `7c46055d7e80f52540ae75d3d4f7844439e6f1449750afc8fa5cde5928065c80`
- `vk5l-s12349d-r4c1.tar.gz.part-001`: 1,900,000,000 bytes, sha256 `fe774990e03d1d58a9d3425aed6370c3e5d43698c461cac3cffb54ca5c838e1e`
- `vk5l-s12349d-r4c1.tar.gz.part-002`: 526,963,898 bytes, sha256 `120907adb2fb2b57cac0cbacd6c176245e9e67c1dc15db69cc673ce681fd2481`

## Restore and use

As for `vk5l-s12349d-r3`: download the release's assets into one directory, then

    git clone --depth 1 --branch v0.4.0 https://github.com/alphal00p/vakint-external-data <checkout>
    bash dataset_restore.sh . <checkout> --overlay

(or a bare revision directory: `bash dataset_restore.sh . <dir>`, which creates `<dir>/vk5l-s12349d-r4c1/`). The tools check every
part and every file against `DATASET.json`. After the restore `sha256sum <checkout>/manifest.json` gives `834d6dbe1a20d960137d08fe317ec886683fe6c3fe1e558553e0c576d3503e19`;
Vakint checks every library file against the area manifest when it loads the directory. The stored sweep data for this
library are the release `data-5l-vk5l-s12349d-r4c1-sw1` (dataset [`vk5l-s12349d-r4c1-sw1`](../vk5l-s12349d-r4c1-sw1/README.md)).

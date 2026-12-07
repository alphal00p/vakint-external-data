# Dataset vk5l-s12349d-r6: the 1L-5L p library, package revision vk5l-s12349d-r6

The RustRed p library `p-library-1-5` (scope 1-5 loops, schema `rustred.p-owner-library.v1`), package revision `vk5l-s12349d-r6`,
for release v0.4.0 of this repository. Its identity (`library.json`, `p_integral/manifest.json`):

    p-library:scope=1-5:P_OWNER_LIBRARY_SEMANTICS=rustred-p-owner-library-2026-11-05,P_CLASS_KEY_VERSION=1,P_CENSUS_VERSION=2,P_PRESENTATION_VERSION=4,P_FAMILIES_VERSION=1,P_GAMMA_TAG_VERSION=1,P_GAMMA_TAG_MAX_M=8,P_GAMMA_TAG_WIDTH=16,P_INSERTION_KERNEL_VERSION=1,P_CARPET_KERNEL_VERSION=1,P_TRIANGLE_TEMPLATE_VERSION=1,P_DIAMOND_TEMPLATE_VERSION=1,P_SCHEME_TEMPLATE_VERSION=5,P_CUSTOM_OWNER_VERSION=2,P_LIBRARY_SCHEMA=rustred.p-owner-library.v1,P_FAMILIES_SCHEMA=rustred.p-families.v1,P_BASIS_LAYER_SCHEMA=rustred.p-basis-layer.v1,P_TOPOLOGY_VERSION=1,P_FAMILIES_5L_VERSION=1,P_TERMINAL_MAP_VERSION=1,P_PACKAGE_REVISION=vk5l-s12349d-r6

Against [`vk5l-s12349d-r4c1`](../vk5l-s12349d-r4c1/README.md) (package revision `vk5l-s12349d-r4`), `vk5l-s12349d-r6`:

1. adds SIX TERMINALS, ids 232-237, each given by an exact stored row in the new file `terminal-map.json`; the four owner tables
   that reach them (nodes T241, T256, T265, T269: `owners/L5T13-9b7d4e83af9d8287.rrbin`, `owners/L5T13-e736aa6a3d5af20f.rrbin`, `owners/L5T14-2981d5a9fe1b11a4.rrbin`, `owners/L5T14-4172e2a49d1da04a.rrbin`) change, and the master catalogue has six more rows (238 in all);
2. ALIGNS every insertion owner's numerator basis with its child's, so that numerators are not rewritten twice: of the 2,080
   insertion owners, 1,899 are re-presented by a tool and 181 were already aligned; this changes their 1,899 family files,
   in `library.json` the slot entries of those presentation records, 218 family byte counts and the label, and the route maps
   `census.rrbin` and `routes.rrbin`, re-chosen and re-verified; the presentation version stays 4. (Item 1 changes `library.json`
   too: the terminal records 232-237, the terminal count, the entry of `terminal-map.json`, the four owner records and the
   identity's `P_TERMINAL_MAP_VERSION=1`.)
3. keeps the orbit file in the form of r4c1's: symmetry groups only for T266, unchanged; every re-presented topology is recorded
   with an empty group under its new fingerprint, so the engine does not search or apply symmetries for it at run time
   (`orbits.rrbin` sha256 `ca3085ebe36e0aa17b303b449fe7e3577e33dc70510e9704e9e8da35feef1e0d`).

Every other library file is byte-identical to r4c1's: against r4c1 one file is new and 1,908 are changed (library.json,
census.rrbin, routes.rrbin, orbits.rrbin, p-master-catalogue.json, 4 owner payloads, 1,899 family files).

**How this revision was made, and why the library generator cannot regenerate it.** `vk5l-s12349d-r6` is NOT an output
of the library generator. It is the candidate library of the revision r5 (never released), frozen and checked by its sha list,
on which a tool then aligned the insertion owners' bases (item 2 above). The generator at presentation version 4 does not
produce these 1,899 presentations. So the NEXT revision of this library is made ON r6, never from the generator alone.

**The master catalogue** (`p-master-catalogue.json`, sha256 `fd9e04ebac016892babed40e8bf6ed0c5dfd4d244f34c40b767412d105d58596`, 238 rows) is that of
the r5 candidate; its `data_version` reads `ggppss-5L-v4-rc7+r5` and is kept so in r6 (vakint names it in its catalogue
messages, never in a value).

**What is needed to read it.** A RustRed that knows the terminal map (`terminal-map.json`); a build without it refuses the
library at load. The rows of the stored sweep data name only the terminals 0-231; the engine expands the six terminals
232-237 through the terminal map.

**How it was checked** (RustRed b1e43c836, the build the candidate was made and checked with): the route maps were
re-verified on r6 itself (a restricted descent passed in 12 of 12 chunks; the routes audit found 554,896 of 554,896 routes
equal; a stale negative control failed as it must). The release candidate, installed from these very assets with the sweep
data of `vk5l-s12349d-r6-sw1` applied, matched its manifests file by file (6,947 library files, 133 sweep files); the cover
verify of the stored rows of the families the four changed owners reach passed (rc 0) and so did the membership verify of the
33 hard rows (rc 0); vakint's eps-bubble suite on the installed library gave 120 of 120 values equal to r4c1's.

**Inherited details, unchanged on purpose.** `library.json`'s `files.census_json` names `census.json`, which the
library does not hold, as in r3c1 and r4c1. Three files of the T266 relations
(`relations/T266-ea3ee0b1379450ef/seg-2026-11-19T2245Z-r3p4-point.jsonl` and two regularity records beside it) name, in a
provenance field, a storage path of the machine where they were made; they are byte-identical since `vk5l-s12349d-r3`
and stay so, because changing them would move published digests. Inside their gzip content, 265 of the 279 owner payloads
(`owners/*.rrbin`) record, in the import provenance of their rule tables, absolute paths of the table files on the machines where
the tables were made (under several directories); 261 of these files are byte-identical to r4c1's and the four that r6 changes
carry the same strings as in r4c1 and r3c1, and the paths serve no value.

**Provenance notes, kept as they are.** The `provenance` texts of the six extra terminals in `terminal-map.json` and the `note`
fields of the catalogue rows 232-237 name internal work units, run labels and cluster job numbers of the makers. RustRed and
vakint parse them and use them for no value and no message; they are part of the files' bytes and so of the pins.

**Pins.** For a program that pins the library, three pins change together: `p_library_sha256` (the content digest of the
library directory: sha256 over every file, path and size framed, directories depth first in name order) becomes
`c70a9180a770b24dad6ec7e26ef6eea91ffa88b9d64c627fc0de3a9c8661d4ab` (was `826e3ca15e2e601b1e183c33df704782114cca93b53753459575a10bb0cf463a` for r4c1), the library path becomes `<new revision
directory>/p_integral/p-library-1-5`, and the node-class files carry a new `# library:` line (re-issued for r6).
Install `vk5l-s12349d-r6` and `vk5l-s12349d-r6-sw1` in ONE step, before the first run on r6: the stored sweep data of the r4c1 line are bound
to another identity, and next to the r6 library vakint ignores them (with a note) and computes through the tables.

The identity of a library holds no digest of its rule tables. Before the first run on `vk5l-s12349d-r6`, delete what a
pre-release copy of the library with OTHER content wrote under the `vk5l-s12349d-r6` identity: RustRed step caches and persistent recipe
caches, RustRed resume states (`RUSTRED_RESUME_DIR`) and vakint's p checkpoints (`p_checkpoint_dir`). A copy whose
`p_library_sha256` is `c70a9180a770b24dad6ec7e26ef6eea91ffa88b9d64c627fc0de3a9c8661d4ab` has this content; what it wrote stays valid.

## Content

- 6,947 files, 8,976,620,143 bytes; `library.json` sha256 `17276178183e404de547d4f42ce470202a9993cceb46a5dd6a8e6114a6f26774`; `terminal-map.json` sha256
  `822bcc1ab9f2ddfdec932ff0a63856dcd11c3cff06407c39fb2b3456a1fb52c6`.
- Area manifest `p_integral/manifest.json` (copy: `p_integral-manifest.json`): sha256 `f4602bdd798036ab481b2c9e519a03b5633914ec3c6e96c9a8711de82ff1f794`, 1,671,851 bytes.
- Root manifest `manifest.json` (v0.4.0, only the key `p_integral` differs from this repository's): sha256 `afe57a1cab8eeae699ec0cabda8e55902cbbd5a31cdf16dfcb90636e28c163a2`.
- Master catalogue (`p-master-catalogue.json`, copy here): sha256 `fd9e04ebac016892babed40e8bf6ed0c5dfd4d244f34c40b767412d105d58596`.

## Archive

One tar.gz stream `vk5l-s12349d-r6.tar.gz` (4,334,809,380 bytes, sha256 `685fb156c1e62eb05deac9b5b2840244a2e5522ab1fba5d11a49b43a51ba8a37`) in
3 parts, assets of the release `data-5l-vk5l-s12349d-r6`:

- `vk5l-s12349d-r6.tar.gz.part-000`: 1,900,000,000 bytes, sha256 `c02f3ac4e527890c1ad67a842eb595a24ddb223067708f3fac8c2cbf46c5bb6d`
- `vk5l-s12349d-r6.tar.gz.part-001`: 1,900,000,000 bytes, sha256 `b2bb75d394bbfb6a918b59c9d0ef8b998e0b83b2295b81db465b1f5fd0a28143`
- `vk5l-s12349d-r6.tar.gz.part-002`: 534,809,380 bytes, sha256 `db1b22013a26833ace054522c020d96ab66638e2715463c495f4928ba5a37874`

## Restore and use

Download the release's assets into one directory, then

    git clone --depth 1 --branch v0.4.0 https://github.com/alphal00p/vakint-external-data <checkout>
    bash dataset_restore.sh . <checkout> --overlay

(or a bare revision directory: `bash dataset_restore.sh . <dir>`, which creates `<dir>/vk5l-s12349d-r6/`). The tools check every
part and every file against `DATASET.json`. After the restore `sha256sum <checkout>/manifest.json` gives `afe57a1cab8eeae699ec0cabda8e55902cbbd5a31cdf16dfcb90636e28c163a2`;
vakint checks every library file against the area manifest when it loads the directory. The stored sweep data for this
library are the release `data-5l-vk5l-s12349d-r6-sw1` (dataset [`vk5l-s12349d-r6-sw1`](../vk5l-s12349d-r6-sw1/README.md)).

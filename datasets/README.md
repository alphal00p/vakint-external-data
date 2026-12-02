# Datasets

A dataset is a RustRed p library too large for this repository, kept as one compressed,
checksummed archive outside it. This directory holds only its light description: one
directory per dataset revision, `datasets/<revision>/`, with

- `DATASET.json` (schema `vakint.external-data.dataset.v1`): the archive (name, bytes,
  sha256), its parts in order (each below 2 GiB; their concatenation is the archive), the
  content (files, bytes, the sha256 of the per-file checksum list, the sha256 of the root
  and area manifests it restores) and the restore command;
- `SHA256SUMS`: the sha256 of every part (`sha256sum -c` format; the whole archive's sha256 is in `DATASET.json`);
- `p_integral-manifest.json`: a byte copy of the `p_integral/manifest.json` the dataset
  restores, which lists every library file with its sha256 and size;
- `p-master-catalogue.json`: the p master catalogue the library ships
  (`p_integral/p-library-<a>-<b>/p-master-catalogue.json` in the dataset, byte-identical);
- `README.md`: revision, sizes, where the archive is, how to restore and use it.

A directory `datasets/<revision>/` that corrects a published dataset holds `INDEX.json` (the digests of the replaced files) instead of
`DATASET.json`, with the corrected `p-master-catalogue.json`, the corrected `p_integral-manifest.json` and the sha256 list of its release
assets.

A directory `datasets/<revision>/` that adds stored sweep data to a published dataset holds `INDEX.json` (schema
`vakint.external-data.sweep-data-addition.v1`: the base revision, the old and new sha256 and size of the two manifests and of every added
file), the new `p_integral-manifest.json` (the base's with the key `sweep_data` added) and the sha256 list of its release assets. The
sweep data themselves (RustRed `rustred.p-sweep-data.v1`: per topology the independent terminals with the exact relations among them,
the terminals on the library's masters, exact reductions keyed by the digest of their demand) are in the release archive, not here.

Nothing here is read by Vakint, and nothing here is part of a release archive or of a managed install. `tools/data.py validate`
checks the descriptions of sweep-data additions (`tools/sweep_data.py datasets`): their records, the new area manifest and its
`sweep_data` entries against the added files, and the chain to the base revision's area manifest. The `p_integral/` area of this repository is
unchanged by a dataset: it keeps listing the 1L-4L library `p-library-1-4`.

A dataset is an overlay of a checkout of this repository at the release it names: its
archive holds `<revision>/manifest.json` (this release's `manifest.json` with only the key
`p_integral` changed), `<revision>/p_integral/manifest.json` (the area manifest, listing
the dataset's library instead of `p-library-1-4`) and the library directory. Restored over
a checkout of that release, it makes the checkout a root for
`Vakint::load_external_data(<checkout>, n)` (Python: `engine.load_external_data(path, max_loop_count=n)`), whose
p library is then the dataset's library: Vakint checks every listed file (sha256 and size)
when it loads it, says once on stderr that the listed library supersedes the built-in one,
and ignores the unlisted `p-library-1-4/` with one stderr line. A restored checkout is a
working tree for loading, not a source tree: `tools/p_integral_area.py validate` reports the
unlisted `p-library-1-4/` files there; run the repository's checks on a clean checkout.

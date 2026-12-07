# Dataset vk5l-s12349d-r6-sw1: stored sweep data and learns for vk5l-s12349d-r6

An addition to [`vk5l-s12349d-r6`](../vk5l-s12349d-r6/README.md) (release `data-5l-vk5l-s12349d-r6`): one directory next to the library,
`p_integral/p-sweep-1-5/`, listed in the area manifest under `sweep_data` and bound to the library's identity. This directory
holds `INDEX.json` (schema `vakint.external-data.sweep-data-addition.v1`), `p_integral-manifest.json` (the area manifest after the
addition), `SHA256SUMS` (the release assets) and `learns/` (the learns manifest and its sums).

The stored sweep data of `vk5l-s12349d-r4c1-sw2e` (the data of `vk5l-s12349d-r4c1-sw2d`; sw2e was a list stage), bound to
the identity of the library revision `vk5l-s12349d-r6`: every `masters.json` re-sealed (no row changed by the seal) and `INDEX.json`
rewritten; no row recomputed; the bases and the result are byte-identical. 64 families, 133 files,
4,047,690,700 bytes, 1 result. The rows name only the library terminals 0-231; the engine expands the six
terminals 232-237 of r6 through its terminal map.

The hard rows of this release are the 52 rows of `vk5l-s12349d-r4c1-sw2e`. Their records (route, value check, routes) are in
the per-row list of the r4c1 line: the newest, of `data-5l-vk5l-s12349d-r4c1-sw2g`, holds all 52 with their current routes, and
its release notes carry the legend of the column `routes`. This release carries no per-row list of its own. The rows first released
in sw2f and sw2g (T282, T271, T273, T275 n18, T279) are not in this release; they come to the r6 line in a later stage.

How it was checked (RustRed b1e43c836): the repository's checker (inventory, schemas, content digests, cross references,
every coefficient read, every result certified at every value) passed; the membership verify of the 33 hard rows added since
`vk5l-s12349d-r4c1-sw1` against the r6 library (every term names a terminal of that library by id, node and key; every coefficient parses in its context; a read-back,
not a value check) passed, and so did the cover verify of the stored rows of the families the four changed owners of r6 reach;
the release candidate, installed from the dataset's assets with these data applied, matched its manifests file by file.

Learns (optional): the manifest `vk5l-s12349d-r6-sw1-learns.json` lists the 104 learn archives of the line under the identity of
`vk5l-s12349d-r6`; every one is an asset of an earlier release named in its entry under `hosted_by` (`data-5l-vk5l-s12349d-r3c1-sw1`, `data-5l-vk5l-s12349d-r3c1-sw2d`, `data-5l-vk5l-s12349d-r4c1-sw1`): the same
files, not uploaded again. Two of them are published in parts (`<archive>.part-*`, listed with their sha256 in
`<archive>.parts.txt`): rebuild each whole archive with `cat`; the learns manifest names and checks the WHOLE archive. All in one
directory:

```sh
gh release download data-5l-vk5l-s12349d-r3c1-sw1 --repo alphal00p/vakint-external-data --dir learns --pattern '*-learn-*'
gh release download data-5l-vk5l-s12349d-r4c1-sw1 --repo alphal00p/vakint-external-data --dir learns --pattern '*-learn-*'
gh release download data-5l-vk5l-s12349d-r3c1-sw2d --repo alphal00p/vakint-external-data --dir learns --pattern '*-learn-*'
gh release download data-5l-vk5l-s12349d-r6-sw1 --repo alphal00p/vakint-external-data --dir learns --pattern 'vk5l-s12349d-r6-sw1-learns.json' --pattern install_learns.py
cd learns && cat vk5l-s12349d-r4c1-sw1-learn-T276-047666-10.tar.zst.part-* > vk5l-s12349d-r4c1-sw1-learn-T276-047666-10.tar.zst
cat vk5l-s12349d-r3c1-sw2d-learn-T270-201629-7.tar.zst.part-* > vk5l-s12349d-r3c1-sw2d-learn-T270-201629-7.tar.zst
python3 -I install_learns.py vk5l-s12349d-r6-sw1-learns.json . [<cache root>]
```

## Install

```sh
gh release download data-5l-vk5l-s12349d-r6-sw1 --repo alphal00p/vakint-external-data --dir sw1 --pattern '*sweep-data.tar.gz' --pattern SHA256SUMS --pattern README.txt
cd sw1 && sha256sum -c --ignore-missing SHA256SUMS && tar -xzf vk5l-s12349d-r6-sw1-sweep-data.tar.gz
python3 -I vk5l-s12349d-r6-sw1/apply_sweep_data.py <revision directory of vk5l-s12349d-r6>
```
`apply_sweep_data.py` checks the files it replaces, refuses any other directory and prints the new root manifest sha256,
`1565ea144e3a3c9e0d82ab69f113d73d516f7d7802c1086e7e9cb152134e16f0` (the revision directory's `manifest.json`). After it: `p_integral/manifest.json` (the area
manifest) sha256 `2d917b0263602fc3c097a6a990308312a4434559ffc6bb96ae15702e7bc30c13`, the sweep data's `p_integral/p-sweep-1-5/INDEX.json`
`30564247b557df4c17c6336870499c6fe1809a39cdf82ece3a4a5b2c57e6da00`; the library is unchanged (`p_library_sha256` `c70a9180a770b24dad6ec7e26ef6eea91ffa88b9d64c627fc0de3a9c8661d4ab`).

Install `vk5l-s12349d-r6` and `vk5l-s12349d-r6-sw1` in ONE step, before the first run on r6: the stored sweep data of the r4c1 line are bound to
another identity, and next to the r6 library vakint ignores them (with a note) and computes through the tables.

## Assets

| asset | bytes | sha256 |
|---|---:|---|
| `README.txt` | 3,949 | `24784ac225e66291f2a4b07eb3585483dc548e69d2b4ac07da625b4237369939` |
| `SHA256SUMS` | 363 | `62b2c7205c9c7f7116d36de2690ae97a8365dfa08f4578f466414686c7c7592a` |
| `install_learns.py` | 10,213 | `45d22d52e14b90089e731327145832676a1d444aaeec54c84296d1728446e51e` |
| `vk5l-s12349d-r6-sw1-learns.json` | 4,571,127 | `44e007d5affa54f1990ecf11cd0a6e592ee555d23103dafe740ad5ba599be8cc` |
| `vk5l-s12349d-r6-sw1-sweep-data.tar.gz` | 1,379,313,197 | `e25f5a6b4fd1e82e35e9b3cba3943acdd2392e6f6f5d457f89f745748d0d55da` |

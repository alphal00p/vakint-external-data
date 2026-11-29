# Dataset vk5l-s12349d-r3c1: catalogue correction of vk5l-s12349d-r3

Same library as [`vk5l-s12349d-r3`](../vk5l-s12349d-r3/README.md): the package revision and identity (`P_PACKAGE_REVISION=vk5l-s12349d-r3`),
owners, relations, routes and all other library files are unchanged. The p master catalogue changes (`ggppss-5L-v4-rc7`, was
`ggppss-5L-v4-rc4a`), together with the copy of the original catalogue in `masters/original/` and the manifests. This directory holds
`INDEX.json` (the digests of the replaced files) instead of a `DATASET.json`: it is a correction of a published dataset, not a dataset.

## What was wrong

Two rows of the catalogue gave wrong values:

- the 11-line corner `PResidual(T216, 1,1,1,1,1,1,1,1,1,1,1,0,...)`: 21 of its 59 pieces lacked a factor
  `(ε G(1,1))^2` (`PGamma(-2)^-2 PGamma(-1)^4 PGamma(1)^2 / (d-3)^2` in the catalogue's notation). The integral is finite, with value
  `(-1)^11 P_(6,4)`, `P_(6,4) = -4096 N_(3,5) + 288 ζ(3) ζ(5) = 71.5060817966...`. The stored row had poles from `ε^-7` on.
- the dotted key `PResidual(T241, 1,1,1,1,1,1,1,1,1,1,1,2,1,0,...)`, whose row contains the T216 row: poles from `ε^-8` instead of `ε^-5`.

A result is affected if its reduction ends on one of these two terminals. Results that do not are unchanged.

## Files

| file | r3 (sha256) | vk5l-s12349d-r3c1 (sha256) |
|---|---|---|
| `manifest.json` | `281cb35e9fdc7f86...` | `790b25cc11ec432a6f2a710069b9e7c880e99535fa1ea33d8852b61705ad2e6b` |
| `p_integral/manifest.json` | `81b1b5f7ce884c31...` | `dff56ff00cf0d70a65cd5423e602704c3292a28726e68c2a07e883bbad4500c4` |
| `p_integral/p-library-1-5/masters/MANIFEST.json` | `5980a4a0719ff4b6...` | `32e42bb88e065936f8aea7cb92a3463ba492b2bdbf4dcdfb1852e75338df41b8` |
| `p_integral/p-library-1-5/masters/original/ggppss_catalogue.ggppss-5L-v3.10.json.gz` | new | `db6780d93e90524c12b7be9d7da3c88035b5e273c519fa9d3bb9f393042b1fe4` |
| `p_integral/p-library-1-5/masters/original/ggppss_catalogue.ggppss-5L-v3.7.json.gz` | `21662aeeab633349...` | removed |
| `p_integral/p-library-1-5/p-master-catalogue.json` | `fa3b6d3f3bd75985...` | `6f6425171b78a8e1401472e2f919eb597f4eb8c10e0dbeda5df6c8e6c9a42d3b` |

## Use

Restore `vk5l-s12349d-r3` as described there, unpack `vk5l-s12349d-r3c1-correction.tar.gz` (sha256 `3f7f870ad2efd4739dcf85440ed9bd92a099ae8a53df7a066034815d2f8b97a5`) and run, in its directory:

```sh
python3 -I apply_correction.py <checkout or bare revision directory>
```

It checks the sha256 of every file it replaces before it writes anything, and refuses a directory that does not hold exactly the
published files; a directory already corrected is left alone. The root manifest sha256 is then `790b25cc11ec432a6f2a710069b9e7c880e99535fa1ea33d8852b61705ad2e6b`, and Vakint checks every
listed file when it loads the directory with `load_external_data`. Without a restore, give the catalogue alone to Vakint with
`VAKINT_P_MASTER_CATALOGUE=<path of p-master-catalogue.json>` (asset of the release, sha256 `6f6425171b78a8e1401472e2f919eb597f4eb8c10e0dbeda5df6c8e6c9a42d3b`).

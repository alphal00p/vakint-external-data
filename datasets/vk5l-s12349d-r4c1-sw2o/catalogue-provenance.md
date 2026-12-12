# p-master-catalogue.e6e811f0+T267+T271+T273+T275+T282+T276+T270+T266.652a3af5f5d8fc98fdd2c879ca361242892591facf4edad8f4e36e10c3057538.json

The eighth file of the corner series. It **REPLACES the seventh file**
(`p-master-catalogue.e6e811f0+T267+T271+T273+T275+T282+T276+T270+T266+T275c+T278c.cee1567cd740bd3f574eab941951e72b47e5901843539515c4c68bf0b820bf72.json`).
The seventh file is superseded and must not be used.

This file is the master catalogue `ggppss-5L-v4-rc8` (sha256
`e6e811f03802f751d6657e3a1ed370af6d7eec3adcb0fc8d6fa3aa574c9f56c8`, the catalogue of stage sw2n) with the eight corner rows of
the sixth file
(`p-master-catalogue.r3c1+T267+T271+T273+T275+T282+T276+T270+T266.e2404084e6a402c6f2c027f7e3d5edb0ad11778aa3b315f6d5260f5f6b09131c.json`)
in place of rc8's eight placeholder rows. No row is closed by a symmetry relation. Load it with `VAKINT_P_MASTER_CATALOGUE`.
Built 2026-12-12T10:37Z (date -u).

- **The file:** 30,776,999 bytes, sha256 `652a3af5f5d8fc98fdd2c879ca361242892591facf4edad8f4e36e10c3057538`, mode 444. It is written as
  the series writes its files: `json.dumps(indent=1)`, named by its sha256.
- **Immutable.** This path is never rewritten; a later change comes as a NEW file.
- **Contents.** 289 masters (rc8's, byte-equal) and 232 terminal rows:
  - the eight corner rows 192 (T266), 195 (T267), 201 (T270), 203 (T271), 205 (T273), 207 (T275), 209 (T276) and 218 (T282),
    byte for byte as in the sixth file, notes included;
  - every other row byte for byte as in rc8 (which equals rc7 on all 232 terminal rows). This includes row 213,
    T278 [1,2,1^12,0^6] (library terminal 184, "R184"), rc8's 949-term row.
- **Placeholder masters.** The 8 records `X(T266:…)`, `X(T267:…)`, `X(T270:…)`, `X(T271:…)`, `X(T273:…)`, `X(T275:…)`, `X(T276:…)`
  and `X(T282:…)` stay declared, byte-equal to rc8's. No row names them.

## Exact deltas
- **rc7 → rc8.** The header field `data_version` (`ggppss-5L-v4-rc7` → `ggppss-5L-v4-rc8`) and 14 master records change. The 232
  terminal rows are identical.
  - **8 added orders (box 47):** ggppss_int(6) at order 5, (8) at 7, (11) at 7, (17) at 6, (38) at 7, (41) at 6, (47) at 7,
    (50) at 6. Each master's `known_through` goes up by one.
  - **6 dependent texts changed:** ggppss_int(40) at order 6, (43) at 4, (52) at 3, (72) at 4, (80) at 3, (249) at 3.
- **Against rc8:** rows 192, 195, 201, 203, 205, 207, 209 and 218, and nothing else. In rc8 each of these eight rows is ONE entry,
  the placeholder master `X(T…)` of its corner; here it is the sixth file's row. The header and all 289 master records are
  byte-equal to rc8's; 224 of the 232 rows are byte-equal, row 213 among them.
- **Against the sixth file:** `data_version` and the 14 master records above. All 232 rows are byte-equal.
- **Against the seventh file:** rows 207 and 213, and nothing else. The header, all 289 master records and the other 230 rows
  are byte-equal.
  - Row 207 (T275) here is the sixth file's unclosed row, 2,028 terms (the seventh file: its closed form, 159 terms).
  - Row 213 (T278 [1,2,1^12]) here is rc8's row, 949 terms (the seventh file: its closed form, 123 terms).
  - Neither row's note carries a closing clause.

## Why the seventh file is replaced
The seventh file replaced two rows by their closed forms, closed = old - lambda x Delta_R170, with Delta_R170 = 0 identically:
row 207 (T275) and row 213 (T278 [1,2,1^12], R184).

**The bare rows agree through eps^-1.** Closing does not change a row's value. Measured on the bare rows, MSbar:
- row 213: rc8's row and the seventh file's row give the same value through eps^-1 (terms 5, value_sha256
  `22297458b783c9ac321edea786ee4a0910d76eddf04e110a7594894db4391d61`), with equal per-order digests at eps^-5 .. eps^-1
  (`06c1bfa08303`, `68764be4c138`, `b6d76122efaa`, `42e7a78bb36c`, `ff4103da3aa9`);
- row 207: the unclosed row (this file's) and the closed row have equal per-order digests at eps^-5 .. eps^-1 (`83ee42223efe`,
  `b22822ea0972`, `7019e1dcd35e`, `21be59f7a29a`, `aa576b9229eb`).

**Full entries need the unclosed rows.** vakint's record replay (example `stack_record_replay`) at GammaLoop 0df4857b + RustRed
653e624a, in the read shape of your FINAL runs (below), through eps^0:
- **Q:41 (box 73)** reads row 213 through eps^1. It completes with rc8's row 213 (value_sha256 `ac7d3cb5…`, equal to its earlier
  reference). With the seventh file it stops with a typed refusal on 50 expected master coefficients.
- **Q:13 (box 74)** reads row 207 through eps^1. It completes with the unclosed row 207 (value_sha256 `fc203071…`, equal to its
  reference with the sixth file). It stops with the same refusal on the seventh file, and on a check catalogue that closes row
  207 only (rc8 + the eight corner rows with row 207 closed, row 213 rc8's; sha256
  `dbba32c991bb136fc56c9fde1be80623b33df0090e0213f0ce85cd05e256538b`). So the closed row 207 alone causes Q:13's refusal, and
  the closed row 213 alone causes Q:41's.
- **The three refusal texts are byte-identical:** 4,007 bytes, sha256
  `34062800dfdc6f323610922a50b1f335b866ffb5bd742adc7037e92b0abfdbe1`. They name the same 50 orders of ggppss_int masters
  (master at order k → first affected result order):
  - first affecting eps^-1 (30): 110@3,4; 12@4; 149@3,4; 151@5,6; 153@6; 155@2,3; 156@3,4; 173@5,6; 36@7,8; 47@8; 48@7;
    53@7,8; 57@6,7; 67@6,7; 71@5,6; 72@5; 81@6,7; 9@5;
  - first affecting eps^0 (20): 110@5; 12@5; 149@5; 151@7; 153@5,7; 155@4; 156@5; 173@7; 36@9; 47@9; 48@8; 53@9; 57@8;
    67@8; 71@7; 72@6; 8@8; 81@8; 9@6.
- **They are R170's artifact, shifted by one order.** The 30 orders that first affect eps^-1 are exactly the 30 lower-sector
  master orders that the bare row 213 (rc8's) needs at eps^0, and exactly the 30 that the bare unclosed row 207 needs at eps^0
  on rc8's masters. Through eps^1 the bare unclosed row 207 needs 53 orders: these 50, plus ggppss_int 250, 253 and 266 at
  order 1.

**Mechanism.** The unclosed rows are not written modulo R170. In a full entry their R170 artifact cancels against the entry's
lower-sector part. Closing ONLY the top row moves the artifact out of the bare row (which helps the row on its own at eps^0) and
into every entry that reads the row with a pole-carrying coefficient, where the lower-sector part no longer cancels it. With a
coefficient starting at eps^-1, the entry then needs the bare row's artifact orders one order deeper, and the catalogue does not
hold them.

**Fail-closed.** No run produced a wrong value. The closed and unclosed forms are the same function; they differ only in which
master orders an entry needs, and strict evaluation refuses on orders it does not hold.

## Completed entries on this file
Every completed record text we hold that reads a changed row (5 of our 23 record texts; the other 18 read no changed row),
re-evaluated with this file [measured 2026-12-12 (date -u)]:
- Tool: vakint's record replay, example `stack_record_replay` at GammaLoop `0df4857b6b105fed4f38b3afd4b59efdc479daa4` + RustRed
  `653e624af81d2bd94490ef2ab511d54a214ec0cd`, binary sha256 `92b3e57a995dc36a14e5a3aa7fc3fe634e0a6bed5b2d3232d472663cb4ab335c`.
- Read shape: strict (`VAKINT_STRICT=1`, `VAKINT_P_DIRECT_STRICT=1`); p sweep always, require_data, stored data beside the library,
  cost 0, min loops 5; the entry's campaign package; one thread; 6 terms (through eps^0);
  `VAKINT_ALLOW_UNKNOWN_MASTER_COEFFICIENTS` unset. Library: the published `vk5l-s12349d-r4c1-sw2n` p-library-1-5 (its own
  catalogue rc8), with `VAKINT_P_MASTER_CATALOGUE` = this file.
- Every run: VALUE, 0 UNKNOWN, 0 Oep, no declined series input.

| entry | box | changed row read (through) | value_sha256 on this file | reference (stack replays of 2026-12-09, GammaLoop b517a9f76c, strict) | |
|---|---|---|---|---|---|
| Q:41 | 73 | 213, T278 [1,2,1^12] (eps^1) | `ac7d3cb552f1682c7b6fc5b15c90db1ff29c73876f60361b4fc48860f38de18d` | strict, no corner file: completes | EQUAL |
| Q:13 | 74 | 207, T275 (eps^1) | `fc203071cbfa0af1304853ade6af801ab215b382895d2a1f4bf62dcc2410a328` | with the sixth file | EQUAL |
| Q:43 | 78 | 195, T267 (eps^1) | `c9808c0ce1e6f291bfff71354f5cc8a92174df9dac9d9e06ed8c25a1007cebda` | with the sixth file | EQUAL |
| Q:0 | 69 | 218, T282 (eps^1) | `77a16fb3eb4636bd0f442906aa9e3b71e586f561e3a3f19a5c004d5822209b7f` | with the sixth file | EQUAL |
| Q:25 | 72 | 203, T271 (eps^1) | `1a3d3303e8184856d0bf72ca1cba62942595ad88a953552ac44ea47d8ee46c37` | with the sixth file | EQUAL |

The references are the lines for these entries in the stack-replay list v2 of 2026-12-09 (sha256
`42e257293e33cfd2c58246a1d79ef32e31ea4a623fa9a559f221631145d7f155`). Q:41 also gives `ac7d3cb5…` on rc8 alone at
0df4857b + 653e624a.

## Reach of every changed row, and what differs from the seventh file
**Order convention** (as in our corner-needs study of 2026-12-07): "through eps^k" means that the entry, evaluated through eps^0,
needs the row through eps^k, so the row's coefficient in the entry starts at eps^-k. If only the entry's eps^-1 is used (a
five-loop counterterm), the row is needed one order less.

**Reach** [read: our per-entry corner-needs table of 2026-12-07, sha256
`a2d0dfac0e4599b963f76d96e356dbb1dfd69f9f2ec6cfdde75cfcfcfc3375b8`, 1,922 open entries; recounted for this file]. Each row is the
14-line terminal of one top; in that table each is read by one box only:

| row | corner | box | in this file | in the seventh file | entries needing it through eps^1 / eps^0 / eps^-1 / eps^-2 / eps^-3; not needing it | completed record texts reading it |
|---|---|---|---|---|---|---|
| 192 | T266 | 75 | the sixth file's | the same | 6 / 5 / 1 / - / -; 50 | none |
| 195 | T267 | 78 | the sixth file's | the same | 25 / 18 / 5 / - / -; 0 | Q:43 |
| 201 | T270 | 76 | the sixth file's | the same | - / 140 / 127 / 7 / -; 0 | none |
| 203 | T271 | 72 | the sixth file's | the same | 128 / 144 / 8 / - / -; 0 | Q:25 |
| 205 | T273 | 71 | the sixth file's | the same | 68 / 70 / 11 / - / -; 0 | none |
| 207 | T275 | 74 | the sixth file's, **unclosed** | closed by R170 | 147 / 119 / 9 / 1 / -; 0 | Q:13 |
| 209 | T276 | 77 | the sixth file's | the same | - / 63 / 48 / 11 / 1; 17 | none |
| 213 | T278 [1,2,1^12] (R184), not a corner | 73 | rc8's, **unchanged** | closed by R170 | 81 / 62 / 3 / 1 / -; 26 | Q:41 |
| 218 | T282 | 69 | the sixth file's | the same | 83 / 58 / 5 / - / -; 0 | Q:0 |

**Completability against the seventh file.**
- **Boxes 69, 71, 72, 75, 76, 77 and 78** read only rows that are byte-identical in the two files: no change. Boxes 70, 79, 46
  and 47 read no changed row.
- **Only box 73 (row 213) and box 74 (row 207) can differ,** and only in whether an entry completes, never in a value: the closed
  and unclosed rows are the same function.
- **Entries that need the row only through eps^-1 or shallower, or not at all, are unaffected:** 3 + 1 + 26 in box 73, 9 + 1 in
  box 74. Every eps^-1-only (counterterm) use of the eps^0 class is unaffected too.
- **Entries that need the row through eps^0 or eps^1:** 62 + 81 = **143** in box 73, 119 + 147 = **266** in box 74.
  - **eps^1 class, measured:** Q:41 (box 73) and Q:13 (box 74) complete ONLY with the unclosed rows (this file) and refuse with
    the R170-closed rows (the seventh file). At eps^-1-only use the eps^1 class is affected too: Q:41's refused orders start to
    matter at eps^-1.
  - **eps^0 class (62 and 119 entries): not measured;** we hold no record text of it. By the mechanism (an inference, not a run), such an entry needs
    the same 30 R170 artifact orders at eps^0 under exactly ONE of the two forms: under the closed row if its lower-sector part
    carries the cancelling artifact (as Q:41's and Q:13's do), under the unclosed row if it does not. Either way the run fails
    closed.
- **Our statement of 2026-12-07 does not hold for full entries.** It said that with closed rows the box-73 and box-74 entries
  need no further order. It composed only the top-sector part of each entry (the maximal cut) and does not see the lower-sector
  part that cancels the unclosed row's artifact. For Q:41 and Q:13 the full entry does the opposite. Any count of completable
  box-73 or box-74 entries built on that statement is not safe; those entries should be measured under this file.

## Depth per row (each row on its own, in the original catalogue basis, with rc8's masters; 0 unknowns up to that order)
| row | node and key | terms | known through |
|---|---|---|---|
| 192 | `T266 [1^5,2,1^8,0^6]` | 102 | eps^0. eps^1 needs ggppss_int 182, 197, 200, 280, 281, each at order 1, named by no relation |
| 195 | `T267 [1^13,2,0^6]` | 509 | eps^0 |
| 201 | `T270 [1^12,2,1,0^6]` | 157 | eps^0. eps^1 needs ggppss_int 182, 197, 245, 253, 256, 257, each at order 1 |
| 203 | `T271 [1^8,2,1^5,0^6]` | 1,293 | eps^0 |
| 205 | `T273 [1^10,2,1^3,0^6]` | 489 | eps^0 |
| 207 | `T275 [2,1^13,0^6]` | 2,028 | **eps^-1 on its own.** At eps^0 it needs 30 lower-sector master orders, all artifacts of R170 (32 with rc7's masters); through eps^1, 53 (the 50 above and ggppss_int 250, 253, 266 at order 1). In a full entry the artifact cancels (Q:13) |
| 209 | `T276 [1,1,2,1^11,0^6]` | 2,359 | eps^0 |
| 213 | `T278 [1,2,1^12,0^6]` (terminal 184; rc8's row, unchanged, not a corner) | 949 | **eps^-1 on its own.** At eps^0 it needs the same 30 R170 artifact orders (32 with rc7's masters). In a full entry the artifact cancels (Q:41) |
| 218 | `T282 [1^13,2,0^6]` | 549 | eps^0 |

## Routes
The dated routes list beside this file, `….routes.20261212T104034Z.tsv`, is the valid statement of routes for this file.
- **Its 8 lines** (T266, T267, T270, T271, T273, T275, T276 and T282; column header included) are byte for byte those of the list
  issued 2026-12-11T09:28:21Z beside the sixth file. T275 (row 207) reads known_through `eps^-1` there, as here.
- **No line for T278 [1,2,1^12,0^6]:** row 213 is rc8's unchanged row, not a corner of the series.
- **Header:** lines 1 and 4 name this file and its issue time, the replacement of the seventh file, and the sixth file.
- **Provenance.** The 8 corner rows, their notes, routes and exact comparisons in d are those of the sixth file, as stated with it
  and in its routes lists; nothing in them changed.

## Note on Q:43 (box 78)
- **The earlier refusal was not a missing master order.** At ec0f7b6e (GammaLoop 2729a848), Q:43's refusal a06a3fce came from the
  exact rational series. The coefficient of `PMaster(ggppss_int_47)` is a polynomial of degree 65 in eps, and the exact series at
  2729a848 refuses any integer power above 64 (`crates/vakint/src/p_integral/rational_series.rs:412`). The evaluation then fell
  back to the generic series, which strict mode refuses (site `fallback:vakint_series_generic`). That is why int_47 never appeared
  in the missed-orders lists.
- **Fixed in GammaLoop `1d8260b5675014a21054bb4a37c74f43b47ec564`** ("admit a power above 64 of a polynomial in eps alone in the
  exact rational series"): for an eps-only base the cap becomes the series' degree bound `MAX_DEGREE` (256 at that commit, 512
  at 0df4857b); any other base keeps 64. 1d8260b567 is an ancestor of b517a9f76c and of 0df4857b.
- **What Q:43 needs from the catalogue.** On rc8 alone it stops on 13 orders: `X(T267:1,1,1,1,1,1,1,1,1,1,1,1,1,2)` at
  eps^-10 .. eps^1 (12) and ggppss_int(259) at eps^1. The T267 corner row (row 195, here as in the sixth file) supplies them.
- **Q:43 completes on rc8 + this file:** VALUE, value_sha256 `c9808c0ce1e6f291bfff71354f5cc8a92174df9dac9d9e06ed8c25a1007cebda`,
  EQUAL to its reference with the sixth file.

## Checks
- **On this file's bytes** [own code, independent of the earlier builders]:
  - built twice: (A) rc8 with ONLY rows 192, 195, 201, 203, 205, 207, 209 and 218 replaced by the sixth file's; (B) the sixth file
    with ONLY `data_version` and the masters replaced by rc8's. Both serialised with `json.dumps(indent=1)`: identical bytes,
    30,776,999 bytes, sha256 `652a3af5…`, equal to the name; ASCII; re-serialises to the same bytes; mode 444;
  - the deltas above checked record by record (header fields, 289 masters, 232 rows) against rc8, the sixth file and the seventh
    file; top-level keys and their order identical in all four files;
  - no row names an `X(T…)` master; the 8 placeholder declarations are present and byte-equal to rc8's; no row's note carries a
    closing clause.
- **vakint on this file's bytes** [measured 2026-12-12T10:38:36Z-10:44:33Z (date -u)]: Q:43 with the tool and read shape
  above, `VAKINT_P_MASTER_CATALOGUE` = this file (the tool's log records its sha256 `652a3af5…`): VALUE, 0 UNKNOWN, 0 Oep, no declined series input, value_sha256
  `c9808c0ce1e6f291bfff71354f5cc8a92174df9dac9d9e06ed8c25a1007cebda`, EQUAL; one thread, 5:56 wall, peak 9.1 GiB.
- **The five completed entries** of the table above [measured 2026-12-12 (date -u) on a file with these same bytes, sha256
  `652a3af5…`]: as listed, each with 0 UNKNOWN and 0 Oep.

## Use
As for the earlier files: set `VAKINT_P_MASTER_CATALOGUE=<path of this file>` in every process that finalises a value of the
affected entries, and record the file's sha256.
- **Use this file in place of the seventh file.** It is the sixth file on the rc8 base: the sixth file's eight corner rows with
  rc8's header and masters.
- **Entries already finalised with the seventh file:** in every box except 73 and 74 they read only rows that are byte-identical
  here, so their values reproduce. In boxes 73 and 74 a completed value is the same function under both files, but whether an
  entry completes can differ (see above): re-run such entries with this file.
- **Entries finalised with the sixth file:** the eight corner rows are the same bytes here; the masters move to rc8 (8 added
  orders, 6 rewritten dependent texts). The four such entries we hold (Q:13, Q:43, Q:0 and Q:25) give the same value_sha256
  with this file at GammaLoop 0df4857b as with the sixth file at b517a9f76c.
- **Nothing else is folded in.** The masters are rc8's, byte for byte: no master order beyond rc8.

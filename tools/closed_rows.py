#!/usr/bin/env python3
"""Closed rows of the hard-row series: the declaration in a dataset's per-row list (hard-rows.tsv), the stage's closures file
(closures.tsv), and the checks (Python stdlib only; BLAKE3 by the `blake3` package or `b3sum` if present, else blake3_ref.py).

A CLOSED row replaces a shipped row by `new = old - multiple x relation`, where the relation is an exact identity between library
terminals (it vanishes as a function), so both rows are the same function. The agreed form (2026-12-07):

- per-row list, the line of the row UPDATED IN PLACE in the stage that closes it (one line per key, as always):
  routes_note: the item `row closed by a symmetry relation` is the last item of the `; ` list, before `; row outside the bases` when
  that suffix is present; value_check ends with exactly ONE clause
  `; closed in <stage> by <relation>: old <16 hex>, new <16 hex>` (no other text after it; the literal `; closed in ` occurs nowhere
  else in the cell); old = the replaced row's shipped checksum, new = the closed row's (= the line's shipped_row_checksum);
- a row first shipped in a form that avoids a relation carries the item `second route agrees modulo a symmetry relation` instead,
  in the same place, and NO clause; a row never carries both items;
- closures.tsv (cumulative, one per stage): a `relation` line per relation (its terms as a row object and their checksum, the proof
  reference), a `closed` line per closed row (family, key, relation, multiple, old, new, stage), a `modulo` line per row of the
  second kind (family, key, relation, stage). The multiple is a term object {"coefficient": <the rows' coefficient syntax>,
  "tag": [[k, e], ...]} (a rational function of d times a tag factor; tags multiply by adding exponents).
A relation line's proof cell is exactly `<file name> sha256:<64 hex>` (the base name of a note the other team reads, and the SHA-256 of
its bytes); stage tokens of the r3c1 / r4c1 line are `sw2a` to `sw2z`; a later stage's closures file begins with the earlier one.
The row checksum: the first 16 hex digits of BLAKE3 of the row's compact JSON (keys in the stored order, separators , and :)."""

from __future__ import annotations

import json
import random
from fractions import Fraction
import re
import subprocess
from pathlib import Path

import sweep_data

CLOSED_ITEM = "row closed by a symmetry relation"
MODULO_ITEM = "second route agrees modulo a symmetry relation"
OUTSIDE_SUFFIX = sweep_data.OUTSIDE_SUFFIX
LITERAL = "; closed in "
CLAUSE = re.compile(r"; closed in (?P<stage>sw2[a-z]) by (?P<relation>[A-Za-z0-9_.+-]+): old (?P<old>[0-9a-f]{16}), new (?P<new>[0-9a-f]{16})\Z")
STAGE = re.compile(r"sw2[a-z]")  # the stage tokens of the r3c1 / r4c1 line, ordered by the letter (agreed form, section 9)
PROOF = re.compile(r"(?P<name>[A-Za-z0-9][A-Za-z0-9_.+-]*) sha256:(?P<sha256>[0-9a-f]{64})")  # a relation line's proof cell
TOKEN = re.compile(r"[A-Za-z0-9_.+-]+")
HEX16 = re.compile(r"[0-9a-f]{16}")
CLOSURES_HEAD = ["kind", "relation", "family", "key", "stage", "multiple", "old", "new", "object", "checksum", "proof"]
CLOSURES_BYTE = re.compile(rb"[^\x09\x0a\x20-\x7e]")


def blake3_16(data):
    """The first 16 hex digits of BLAKE3 (32-byte output) of `data`."""
    try:
        import blake3
        return blake3.blake3(data).hexdigest()[:16]
    except ImportError:
        pass
    try:
        done = subprocess.run(["b3sum", "--no-names"], input=data, capture_output=True, check=True)
        return done.stdout.decode().split()[0][:16]
    except (OSError, subprocess.CalledProcessError):
        import blake3_ref
        return blake3_ref.blake3_hex(data)[:16]


def row_checksum(row):
    return blake3_16(json.dumps(row, separators=(",", ":")).encode("ascii"))


def declarations(path):
    """{(family, key text): {"kind": "closed" | "modulo", "line", and for "closed": "stage", "relation", "old", "new"}} of a per-row
    list, with the vocabulary rules enforced (see the module docstring); a list without routes_note / value_check declares nothing."""
    head, rows = sweep_data.list_cells(path)
    col = {name: i for i, name in enumerate(head)}
    if "routes_note" not in col or "value_check" not in col:
        return {}
    out = {}
    for number, cells in rows:
        where = f"{path}: line {number}"
        note, check = cells[col["routes_note"]], cells[col["value_check"]]
        items = (note[:-len(OUTSIDE_SUFFIX)] if note.endswith(OUTSIDE_SUFFIX) else note).split("; ")
        kinds = [item for item in (CLOSED_ITEM, MODULO_ITEM) if item in items]
        if len(kinds) > 1:
            raise ValueError(f"{where}: routes_note carries both {CLOSED_ITEM!r} and {MODULO_ITEM!r}")
        if kinds and (items.count(kinds[0]) != 1 or items[-1] != kinds[0]):
            raise ValueError(f"{where}: the item {kinds[0]!r} is not the last item of routes_note (before "
                             f"{OUTSIDE_SUFFIX[2:]!r} when present) or is there twice")
        if kinds and items[:-1] == ["-"]:  # proposal section 10: the item stands ALONE where the note was `-`
            raise ValueError(f"{where}: routes_note {note!r}: the item stands alone where there is no other note, not after '-'")
        count = check.count(LITERAL)
        if count > 1:
            raise ValueError(f"{where}: value_check holds {LITERAL!r} {count} times (a row is closed at most once)")
        clause = CLAUSE.search(check) if count else None
        if count and not clause:
            raise ValueError(f"{where}: value_check holds {LITERAL!r} but does not END with the clause "
                             "'; closed in <stage> by <relation>: old <16 hex>, new <16 hex>'")
        if bool(clause) != (kinds == [CLOSED_ITEM]):
            raise ValueError(f"{where}: the item {CLOSED_ITEM!r} and the closing clause come together (item "
                             f"{'present' if kinds == [CLOSED_ITEM] else 'absent'}, clause {'present' if clause else 'absent'})")
        pair = (cells[col["family"]], cells[col["terminal"]])
        if clause:
            decl = dict(kind="closed", line=number, **clause.groupdict())
            if "shipped_row_checksum" in col and cells[col["shipped_row_checksum"]] != decl["new"]:
                raise ValueError(f"{where}: the clause's new checksum {decl['new']} is not the line's shipped_row_checksum "
                                 f"{cells[col['shipped_row_checksum']]}")
            out[pair] = decl
        elif kinds == [MODULO_ITEM]:
            out[pair] = dict(kind="modulo", line=number)
    return out


def term_object(text, where):
    value = json.loads(text, object_pairs_hook=sweep_data.one_spelling)
    sweep_data.keys_exactly(value, ("coefficient", "tag"), where)
    tag = value["tag"]
    if not isinstance(tag, list) or not all(isinstance(t, list) and len(t) == 2 and all(type(x) is int for x in t) for t in tag):
        raise ValueError(f"{where}: tag {tag!r} is not a list of [integer, integer] pairs")
    if [k for k, _ in tag] != sorted({k for k, _ in tag}) or any(e == 0 for _, e in tag):
        raise ValueError(f"{where}: tag {tag!r} is not sorted by label, without repeats and zero exponents")
    coefficient = value["coefficient"]
    if not isinstance(coefficient, str) or coefficient != coefficient.strip():  # (sw2l, gate sw2k K3 L2) one spelling: no blank at an end
        raise ValueError(f"{where}: the coefficient {coefficient!r} is not a string without leading or trailing blanks")
    try:  # read AND evaluated once (a malformed coefficient is refused here, not only by `replaced`)
        sweep_data.Expression(coefficient).value(random.Random(0).randrange(1 << 20, sweep_data.PRIME))
    except ZeroDivisionError:
        raise ValueError(f"{where}: the coefficient has a zero denominator at the test point") from None
    except ValueError as error:  # (sw2l, gate sw2k K3 L2) the reader's error names the file and the line
        raise ValueError(f"{where}: the coefficient: {error}") from None
    return value


def read_closures(path):
    """The stage's closures file, read strictly: ({relation: its terms}, {(family, key text): its closed / modulo line})."""
    raw = Path(path).read_bytes()
    bad = CLOSURES_BYTE.search(raw)
    if bad:
        raise ValueError(f"{path}: byte {raw[bad.start()]:#04x} at offset {bad.start()}: only printable ASCII, TAB and LF")
    lines = raw.decode("ascii").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if not lines or lines[0].split("\t") != CLOSURES_HEAD:
        raise ValueError(f"{path}: the header is not {chr(9).join(CLOSURES_HEAD)!r}")
    relations, rows, proofs = {}, {}, {}
    for number, line in enumerate(lines[1:], 2):
        where = f"{path}: line {number}"
        cells = line.split("\t")
        if len(cells) != len(CLOSURES_HEAD):
            raise ValueError(f"{where}: {len(cells)} cells, the header {len(CLOSURES_HEAD)}")
        c = dict(zip(CLOSURES_HEAD, cells))
        if not TOKEN.fullmatch(c["relation"]) or not STAGE.fullmatch(c["stage"]):
            raise ValueError(f"{where}: relation {c['relation']!r} is not a single token or stage {c['stage']!r} is not sw2a .. sw2z")
        unused = {"relation": ("family", "key", "multiple", "old", "new"), "closed": ("object", "checksum", "proof"),
                  "modulo": ("multiple", "old", "new", "object", "checksum", "proof")}.get(c["kind"])
        if unused is None:
            raise ValueError(f"{where}: kind {c['kind']!r} is not relation, closed or modulo")
        if any(c[name] != "-" for name in unused):
            raise ValueError(f"{where}: a {c['kind']} line must hold '-' in {', '.join(unused)}")
        if c["kind"] == "relation":
            if c["relation"] in relations:
                raise ValueError(f"{where}: the relation {c['relation']} is listed twice")
            obj = json.loads(c["object"], object_pairs_hook=sweep_data.one_spelling)
            sweep_data.keys_exactly(obj, ("terms",), f"{where}: object")
            for term in obj["terms"]:
                sweep_data.keys_exactly(term, ("basis", "tag", "coefficient"), f"{where}: term")
                term_object(json.dumps({"coefficient": term["coefficient"], "tag": term["tag"]}), f"{where}: term")
            if json.dumps(obj, separators=(",", ":")) != c["object"] or blake3_16(c["object"].encode()) != c["checksum"]:
                raise ValueError(f"{where}: the relation's object is not compact JSON or its checksum is not {c['checksum']}")
            if not PROOF.fullmatch(c["proof"]):
                raise ValueError(f"{where}: the proof cell {c['proof']!r} is not '<file name> sha256:<64 hex>' (counts as no proof)")
            proofs[c["relation"]] = PROOF.fullmatch(c["proof"]).groupdict()
            relations[c["relation"]] = obj["terms"]
            continue
        if c["relation"] not in relations:
            raise ValueError(f"{where}: the relation {c['relation']} is not listed on an earlier line")
        key = json.loads(c["key"])
        if not isinstance(key, list) or json.dumps(key, separators=(",", ":")) != c["key"] or not all(type(p) is int for p in key):
            raise ValueError(f"{where}: key {c['key']!r} is not a compact list of integers")
        pair = (c["family"], c["key"])
        if pair in rows:
            raise ValueError(f"{where}: a second line for {c['family']} {c['key']}")
        if c["kind"] == "closed":
            if not (HEX16.fullmatch(c["old"]) and HEX16.fullmatch(c["new"])):
                raise ValueError(f"{where}: old / new are not 16 lower-case hex digits")
            multiple = term_object(c["multiple"], f"{where}: multiple")
            # (sw2l, gate sw2k K3 L2) the one spelling: compact JSON with the keys in the order coefficient, then tag
            if json.dumps({"coefficient": multiple["coefficient"], "tag": multiple["tag"]}, separators=(",", ":")) != c["multiple"]:
                raise ValueError(f"{where}: the multiple is not compact JSON (coefficient, then tag)")
            c["multiple"] = multiple
        rows[pair] = c
    return relations, rows


def proof_files(closures, folder):
    """Each relation line's proof note: the file `<folder>/<name>` exists and its SHA-256 is the cell's; returns the notes checked."""
    import hashlib
    lines = Path(closures).read_text(encoding="ascii").splitlines()[1:]
    seen = {}
    for line in lines:
        c = dict(zip(CLOSURES_HEAD, line.split("\t")))
        if c["kind"] == "relation":
            m = PROOF.fullmatch(c["proof"])
            if not m:
                raise ValueError(f"{c['relation']}: the proof cell is not '<file name> sha256:<64 hex>'")
            note = Path(folder) / m["name"]
            if not note.is_file() or hashlib.sha256(note.read_bytes()).hexdigest() != m["sha256"]:
                raise ValueError(f"{c['relation']}: the proof note {m['name']} is absent from {folder} or not of sha256 {m['sha256']}")
            seen[m["name"]] = m["sha256"]
    return seen


def cumulative(earlier, later):
    """A later stage's closures file begins with the earlier file's lines, byte-identical and in order (the same header)."""
    a, b = Path(earlier).read_bytes(), Path(later).read_bytes()
    if not b.startswith(a):
        raise ValueError(f"{later} does not begin with the lines of {earlier}, byte-identical and in order")
    return len(a.splitlines()) - 1


def check_closures(declared, closures):
    """The per-row list's declarations against the closures file: the same closed rows (stage, relation, old, new) and the same
    rows of the second kind, nothing more on either side. Returns (declarations, relations, closure lines)."""
    decl = declarations(declared)
    if closures is None:
        if decl:
            raise ValueError(f"{declared} declares closed rows or rows of the second kind: give the stage's closures file")
        return decl, {}, {}
    relations, rows = read_closures(closures)
    for pair, d in decl.items():
        c = rows.get(pair)
        if c is None or c["kind"] != d["kind"]:
            raise ValueError(f"{pair[0]} {pair[1]}: declared {d['kind']} in the list, not so in the closures file")
        if d["kind"] == "closed" and any(c[k] != d[k] for k in ("stage", "relation", "old", "new")):
            raise ValueError(f"{pair[0]} {pair[1]}: the list's clause and the closures file's line differ")
    extra = sorted(set(rows) - set(decl))
    if extra:
        raise ValueError(f"the closures file has lines the list does not declare: {extra[:3]}")
    return decl, relations, rows


def family_rows(directory, family):
    index = sweep_data.read_json(Path(directory) / sweep_data.INDEX)
    entry = next((f for f in index["families"] if f["family"] == family), None)
    if entry is None:
        return None
    return {json.dumps(r["terminal"], separators=(",", ":")): r
            for m in entry["masters"] for r in sweep_data.read_json(Path(directory) / m["file"])["rows"]}


def check_tree(directory, decl):
    """Every closed row the list declares is in the tree with the declared NEW checksum (each family file parsed once)."""
    by_family = {}
    for (family, key), d in sorted(decl.items()):
        if d["kind"] == "closed":
            by_family.setdefault(family, []).append((key, d))
    for family, items in by_family.items():
        rows = family_rows(directory, family) or {}
        for key, d in items:
            if key not in rows or row_checksum(rows[key]) != d["new"]:
                raise ValueError(f"{family} {key}: the tree holds no row with the declared new checksum {d['new']}")
    return sum(d["kind"] == "closed" for d in decl.values())


def routes_notes(previous, declared, stage, decl, older):
    """Proposal section 10 between the older list and the newer one: with N the older routes_note of a row (a final
    `; row outside the bases` taken off and put back at the very end), a row closed in `stage` has the note CLOSED_ITEM alone when
    N is `-`, else `<N>; CLOSED_ITEM`, N byte for byte; the MODULO_ITEM stands only on the line of the stage that first ships the
    row (a row of the older list does not gain it)."""
    head, lines = sweep_data.list_cells(previous)
    col = {n: i for i, n in enumerate(head)}
    if "routes_note" not in col:  # an older list without the column (before routes_note existed) gives no earlier note
        return
    old_notes = {(c[col["family"]], c[col["terminal"]]): c[col["routes_note"]] for _, c in lines}
    head, lines = sweep_data.list_cells(declared)
    col = {n: i for i, n in enumerate(head)}
    for number, c in lines:
        pair, note = (c[col["family"]], c[col["terminal"]]), c[col["routes_note"]]
        d = decl.get(pair)
        if d and d["kind"] == "closed" and d["stage"] == stage:
            old = old_notes.get(pair)
            if old is None:
                continue  # the clause on a row the older list lacks is refused by replaced() itself
            outside = old.endswith(OUTSIDE_SUFFIX)
            n = old[:-len(OUTSIDE_SUFFIX)] if outside else old
            want = (CLOSED_ITEM if n == "-" else f"{n}; {CLOSED_ITEM}") + (OUTSIDE_SUFFIX if outside else "")
            if note != want:
                raise ValueError(f"{declared}: line {number}: routes_note {note!r} is not the earlier note with the item: {want!r}")
        elif d and d["kind"] == "modulo" and pair in old_notes and pair not in older:
            raise ValueError(f"{declared}: line {number}: the item {MODULO_ITEM!r} stands only on the line of the stage that "
                             "first ships the row")


def _list_lines(path):
    """(line number, the line's text) of a per-row list, the header excluded."""
    lines = Path(path).read_text(encoding="utf-8").split("\n")
    return [(n, line) for n, line in enumerate(lines[1:], 2) if line]


def tag_product(a, b):
    out = {}
    for k, e in list(a) + list(b):
        out[k] = out.get(k, 0) + e
    return tuple((k, e) for k, e in sorted(out.items()) if e)


def term_values(terms, d, factor=None):
    """{(basis, tag): value mod PRIME at d} of a row's terms, each multiplied by `factor` (a term object) when given."""
    out = {}
    fc = sweep_data.Expression(factor["coefficient"]).value(d) if factor else 1
    ft = factor["tag"] if factor else []
    for term in terms:
        k = (json.dumps(term["basis"], sort_keys=True), tag_product(term["tag"], ft))
        out[k] = (out.get(k, 0) + fc * sweep_data.Expression(term["coefficient"]).value(d)) % sweep_data.PRIME
    return out


class ExactExpression(sweep_data.Expression):
    """sweep_data.Expression evaluated EXACTLY: rational arithmetic (fractions.Fraction) at a rational d, no modulus."""

    def sum(self):
        sign = -1 if self.take("-") else (self.take("+") and 1) or 1
        total = sign * self.product()
        while True:
            if self.take("+"):
                total += self.product()
            elif self.take("-"):
                total -= self.product()
            else:
                return total

    def product(self):
        total = self.power()
        while True:
            if self.take("*"):
                total *= self.power()
            elif self.take("/"):
                divisor = self.power()
                if divisor == 0:
                    raise ZeroDivisionError("a zero denominator (a division by zero) at the point")
                total /= divisor
            else:
                return total

    def power(self):
        base = self.atom()
        if self.take("^"):
            negative = self.take("-")
            kind, text = self.peek()
            if kind != "number":
                raise ValueError("an exponent must be an integer")
            self.at += 1
            exponent = int(text)
            if negative and base == 0:
                raise ZeroDivisionError("a negative power of zero")
            return base ** (-exponent if negative else exponent)
        return base

    def atom(self):
        kind, text = self.peek()
        if kind == "number":
            self.at += 1
            return Fraction(int(text))
        if kind == "name":
            if text != "d":
                raise ValueError(f"the symbol {text!r} is not the dimension d")
            self.at += 1
            return self.d
        if self.take("("):
            value = self.sum()
            if not self.take(")"):
                raise ValueError("a missing ')'")
            return value
        if self.take("-"):
            return -self.atom()
        raise ValueError(f"unexpected {text!r}")


def exact_values(terms, d, factor=None):
    """{(basis, tag): exact value at the rational d} of a row's terms, each multiplied by `factor` (a term object) when given."""
    out = {}
    fc = ExactExpression(factor["coefficient"]).value(d) if factor else 1
    ft = factor["tag"] if factor else []
    for term in terms:
        k = (json.dumps(term["basis"], sort_keys=True), tag_product(term["tag"], ft))
        out[k] = out.get(k, 0) + fc * ExactExpression(term["coefficient"]).value(d)
    return out


def identity_holds(old, new, multiple, relation, seed=None, points=2):
    """new = old - multiple x relation on every (basis, tag), EXACTLY: rational arithmetic at `points` random rational d (no
    modulus; a coefficient off by any nonzero rational function of d is caught unless it vanishes at both points)."""
    rng = random.Random(seed)
    for _ in range(points):
        for _attempt in range(8):  # a random rational d on a pole of a coefficient (vanishingly rare): another point
            d = Fraction(rng.randrange(1, 1 << 40), rng.randrange(1, 1 << 40)) * rng.choice((1, -1))
            try:
                a, b, r = exact_values(old["terms"], d), exact_values(new["terms"], d), exact_values(relation, d, multiple)
                break
            except ZeroDivisionError:
                continue
        else:
            raise ValueError("eight random rational points all hit a zero denominator")
        for k in set(a) | set(b) | set(r):
            if a.get(k, 0) - r.get(k, 0) - b.get(k, 0) != 0:
                return False
    return True


def replaced(old_dir, new_dir, stage, declared, closures, previous=None, seed=None, previous_closures=None):
    """Between consecutive stages: every row of the older tree is in the newer one byte-identical (compact JSON), EXCEPT the rows
    whose closing clause names `stage`: for those the older row has the old checksum, the newer row the new one, the identity
    new = old - multiple x relation holds on every term, and (with `previous`, the older stage's list) routes are unchanged. A changed
    row without such a clause, a removed row or family, or a clause naming `stage` on a row the older tree does not hold, is refused.
    Across stages (with `previous`): a line of the older list that carries a clause is in the newer list byte-identical (a row is
    closed at most once), and a line of the newer list whose clause names another stage than `stage` is in the older list
    byte-identical (a clause is written only by the stage it names); when the older list declares closed rows, `previous_closures` (the older stage's closures file) is
    required and the newer closures file begins with it byte for byte (cumulative)."""
    decl, relations, rows = check_closures(declared, closures)
    if previous is not None:
        older = declarations(previous)
        routes_notes(previous, declared, stage, decl, older)
        if older and previous_closures is None:
            raise ValueError(f"{previous} declares closed rows: give the older stage's closures file (--previous-closures)")
        new_lines = {line for _, line in _list_lines(declared)}
        for _, line in _list_lines(previous):
            if "; closed in " in line and line not in new_lines:
                raise ValueError(f"a line the older list closed is not in the newer list byte-identical: {line[:80]!r}")
        # (sw2l, gate sw2k K3 L1) a clause is written only by its own stage: a clause naming another stage stands on a line the
        # older list holds byte-identical (no back-dated clause on a line the older list did not close)
        old_lines = {line for _, line in _list_lines(previous)}
        head, lines = sweep_data.list_cells(declared)
        col = {n: i for i, n in enumerate(head)}
        for number, c in lines:
            d = decl.get((c[col["family"]], c[col["terminal"]]))
            if d and d["kind"] == "closed" and d["stage"] != stage and "\t".join(c) not in old_lines:
                raise ValueError(f"{declared}: line {number}: a clause naming {d['stage']}, not {stage}, on a line the older list "
                                 "does not hold byte-identical (a clause is written only by the stage it names)")
    if previous_closures is not None:
        cumulative(previous_closures, closures)
    here = {pair: rows[pair] for pair, d in decl.items() if d["kind"] == "closed" and d["stage"] == stage}
    if previous is not None:
        head, lines = sweep_data.list_cells(previous)
        col = {n: i for i, n in enumerate(head)}
        old_routes = {(c[col["family"]], c[col["terminal"]]): c[col["routes"]] for _, c in lines}
        head, lines = sweep_data.list_cells(declared)
        col = {n: i for i, n in enumerate(head)}
        for _, c in lines:
            pair = (c[col["family"]], c[col["terminal"]])
            if pair in here and old_routes.get(pair) != c[col["routes"]]:
                raise ValueError(f"{pair[0]} {pair[1]}: routes changed by the closure ({old_routes.get(pair)} -> {c[col['routes']]})")
    old_index = sweep_data.read_json(Path(old_dir) / sweep_data.INDEX)
    compared, seen = 0, set()
    for family in [f["family"] for f in old_index["families"]]:
        old_rows, new_rows = family_rows(old_dir, family), family_rows(new_dir, family)
        if new_rows is None:
            raise ValueError(f"{family}: in the older tree, not in the newer")
        for key, row in old_rows.items():
            compared += 1
            other = new_rows.get(key)
            if other is None:
                raise ValueError(f"{family} {key}: a row of the older tree is not in the newer")
            if (family, key) in here:
                seen.add((family, key))
                c = here[(family, key)]
                if row_checksum(row) != c["old"] or row_checksum(other) != c["new"]:
                    raise ValueError(f"{family} {key}: the older / newer row does not have the declared old / new checksum")
                if not identity_holds(row, other, c["multiple"], relations[c["relation"]], seed):
                    raise ValueError(f"{family} {key}: new = old - multiple x {c['relation']} does not hold")
            elif json.dumps(other, separators=(",", ":")) != json.dumps(row, separators=(",", ":")):  # the compact JSON text
                raise ValueError(f"{family} {key}: changed without a closing clause naming {stage}")
    missing = sorted(set(here) - seen)
    if missing:
        raise ValueError(f"a closing clause names {stage} on rows the older tree does not hold: {missing[:3]}")
    return {"rows_compared": compared, "closed": len(seen), "stage": stage}

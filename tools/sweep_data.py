#!/usr/bin/env python3
"""Sweep data of a p library (RustRed `rustred.p-sweep-data.v1`), checked without RustRed (Python stdlib only).

A directory of sweep data is bound to one p library by its identity and holds, per topology (a presentation's
family name):

    INDEX.json                         rustred.p-sweep-data.v1: {"schema", "library": <identity>,
                                       "families": [{"family", "slots", "bases": [{"file", "digest"}],
                                                     "masters": [{"file", "digest"}]}],
                                       "results": [{"digest", "family", "file", "sums", "basis"}]}
    <family>/basis[.<n>].json          rustred.tangent-sweep-basis.v1: independent terminals, the exact relations
                                       of the other terminals of a box through them
    <family>/masters[.<n>].json        rustred.p-terminal-masters.v1: the terminals on the library's masters
    <family>/results/<digest16>.json   rustred.tangent-sweep-report.v1: an exact reduction, keyed by the digest
                                       of its demand

The checks here: the inventory (exactly INDEX.json and the files it lists), schemas and keys, the digests the
index records equal to the files' own, cross references (a result is on the terminals of its basis, masters
rows of terminals of a basis or rows outside the bases that the dataset's per-row list declares, relation indices
in range), no JSON object naming a key twice, and every coefficient read as a rational function of
`d` and evaluated at a random point modulo 2^61 - 1 (no zero denominator). The content digests themselves
(blake3) are recomputed by RustRed when it reads the files (`rustred tangent-sweep-data verify`), and the values
are checked against the engine before a release; the sha256 of every file is in the area manifest.

Commands:
  check DIR [--identity TEXT] [--declared LIST [--closures CLOSURES]]
                                   check a directory of sweep data; print its families, results and bytes;
                                   LIST: the revision's own per-row list (datasets/<revision>/hard-rows.tsv), read
                                   at once; it declares the rows outside the bases and the closed rows;
                                   CLOSURES: the revision's closures file (datasets/<revision>/closures.tsv), needed
                                   when the list declares closed rows (closed_rows.py)
  replaced OLDER NEWER --stage STAGE --declared LIST --closures CLOSURES [--previous OLDLIST [--previous-closures OLDCLOSURES]]
                                   two trees of consecutive stages (each an installed tree's root or its
                                   p_integral/p-sweep-1-5 directory): every row of OLDER is in NEWER byte-identical
                                   (compact JSON text), except the rows whose closing clause names STAGE, each with
                                   its declared old / new checksum and new = old - multiple x relation on every term,
                                   exactly (rational arithmetic at two random rational d)
  datasets                        check the descriptions of sweep-data additions in datasets/<revision>/
                                   (INDEX.json of schema vakint.external-data.sweep-data-addition.v1); also run by
                                   `tools/data.py validate`
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import sys
from pathlib import Path

DATA_SCHEMA = "rustred.p-sweep-data.v1"
BASIS_SCHEMA = "rustred.tangent-sweep-basis.v1"
MASTERS_SCHEMA = "rustred.p-terminal-masters.v1"
REPORT_SCHEMA = "rustred.tangent-sweep-report.v1"
INDEX = "INDEX.json"
PRIME = (1 << 61) - 1
HEX64 = re.compile(r"[0-9a-f]{64}")
TOKEN = re.compile(r"\s*(?:(?P<number>[0-9]+)|(?P<name>[A-Za-z_][A-Za-z0-9_]*)|(?P<op>[-+*/^()]))")


def one_spelling(pairs):
    """A JSON object of the data names every key once (RustRed's reader refuses a key named twice as well)."""
    names = [name for name, _ in pairs]
    if len(set(names)) != len(names):
        raise ValueError(f"an object names a key twice: {sorted({name for name in names if names.count(name) > 1})}")
    return dict(pairs)


def read_json(path):
    with open(path, encoding="utf-8") as stream:
        try:
            return json.load(stream, object_pairs_hook=one_spelling)
        except ValueError as error:
            raise ValueError(f"{path}: {error}") from None


class Expression:
    """A rational expression of integers and the symbol `d` (+ - * / ^ and parentheses), evaluated modulo PRIME."""

    def __init__(self, text):
        self.tokens = []
        position = 0
        text = text.rstrip()
        while position < len(text):
            match = TOKEN.match(text, position)
            if not match or match.end() == position:
                raise ValueError(f"cannot read {text[position:position + 20]!r}")
            kind = match.lastgroup
            self.tokens.append((kind, match.group(kind)))
            position = match.end()
        if not self.tokens:
            raise ValueError("an empty coefficient")

    def value(self, d):
        self.at, self.d = 0, d
        result = self.sum()
        if self.at != len(self.tokens):
            raise ValueError(f"unexpected {self.tokens[self.at][1]!r}")
        return result

    def peek(self):
        return self.tokens[self.at] if self.at < len(self.tokens) else (None, None)

    def take(self, op):
        if self.peek() == ("op", op):
            self.at += 1
            return True
        return False

    def sum(self):
        sign = -1 if self.take("-") else (self.take("+") and 1) or 1
        total = sign * self.product() % PRIME
        while True:
            if self.take("+"):
                total = (total + self.product()) % PRIME
            elif self.take("-"):
                total = (total - self.product()) % PRIME
            else:
                return total

    def product(self):
        total = self.power()
        while True:
            if self.take("*"):
                total = total * self.power() % PRIME
            elif self.take("/"):
                divisor = self.power()
                if divisor == 0:
                    raise ZeroDivisionError("a zero denominator (a division by zero) at the point")
                total = total * pow(divisor, PRIME - 2, PRIME) % PRIME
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
            if negative:
                if base == 0:
                    raise ZeroDivisionError("a negative power of zero")
                base = pow(base, PRIME - 2, PRIME)
            return pow(base, exponent, PRIME)
        return base

    def atom(self):
        kind, text = self.peek()
        if kind == "number":
            self.at += 1
            return int(text) % PRIME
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
            return -self.atom() % PRIME
        raise ValueError(f"unexpected {text!r}")


def check_fraction(numerator, denominator, d, where):
    """`numerator / denominator` is a rational function of d with a nonzero denominator at d."""
    try:
        Expression(numerator).value(d)
        if Expression(denominator).value(d) == 0:
            raise ValueError("the denominator vanishes at a random point")
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{where}: coefficient ({numerator})/({denominator}): {error}") from None


def plain(name):
    path = Path(name)
    if not name or path.is_absolute() or any(part in ("", ".", "..") for part in path.parts) or "\\" in name:
        raise ValueError(f"{name!r} is not a plain relative path")
    return name


def keys_exactly(value, keys, where, optional=()):
    if not isinstance(value, dict) or not set(keys) <= set(value) <= set(keys) | set(optional):
        raise ValueError(f"{where}: keys {sorted(value) if isinstance(value, dict) else value!r}, "
                         f"expected {sorted(keys)}")


def check_powers(powers, slots, where):
    if not isinstance(powers, list) or len(powers) != slots or not all(type(p) is int for p in powers):
        raise ValueError(f"{where}: {powers!r} is not a list of {slots} powers")


def check_basis(path, d):
    basis = read_json(path)
    keys_exactly(basis, ("schema", "digest", "family", "top", "box", "terminals", "relations"), path.name)
    if basis["schema"] != BASIS_SCHEMA:
        raise ValueError(f"{path}: schema {basis['schema']!r}")
    family = basis["family"]
    keys_exactly(family, ("name", "loops", "slots"), f"{path}: family")
    slots = len(family["slots"])
    if not all(isinstance(line, int) and 0 <= line < slots for line in basis["top"]) or not basis["top"]:
        raise ValueError(f"{path}: top {basis['top']!r}")
    keys_exactly(basis["box"], ("dotted", "rank_and_pinched"), f"{path}: box")
    seen = set()
    for terminal in basis["terminals"] + [relation["dropped"] for relation in basis["relations"]]:
        check_powers(terminal, slots, path)
        if tuple(terminal) in seen:
            raise ValueError(f"{path}: the terminal {terminal} is listed twice")
        seen.add(tuple(terminal))
    for relation in basis["relations"]:
        keys_exactly(relation, ("dropped", "terms"), f"{path}: relation")
        for index, numerator, denominator in relation["terms"]:
            if not 0 <= index < len(basis["terminals"]):
                raise ValueError(f"{path}: a relation of {relation['dropped']} names terminal {index}")
            check_fraction(numerator, denominator, d, f"{path}: relation of {relation['dropped']}")
    return basis


# The per-row list of a dataset (hard-rows.tsv) declares a row outside the bases of its family by this exact suffix of its cell
# routes_note (fixed 2026-12-06; it never changes in later stages).
OUTSIDE_SUFFIX = "; row outside the bases"
# a byte a per-row list may not hold: anything but printable ASCII, TAB and LF, and the double quote
LIST_BYTE = re.compile(rb'[^\x09\x0a\x20-\x7e]|"')
# the longest cell of a per-row list: csv's default field_size_limit(), beyond which a csv reader of the list stops
LIST_CELL = 131072


def declared_outside(path):
    """The (family, terminal) pairs that a dataset's per-row list (hard-rows.tsv) declares as rows outside the bases: its lines
    whose cell routes_note ends with OUTSIDE_SUFFIX. A list without the column routes_note declares nothing. Read strictly by
    list_cells()."""
    head, rows = list_cells(path)
    if "routes_note" not in head:
        return set()
    family, terminal, note = head.index("family"), head.index("terminal"), head.index("routes_note")
    return {(cells[family], tuple(json.loads(cells[terminal]))) for _, cells in rows if cells[note].endswith(OUTSIDE_SUFFIX)}


def list_cells(path):
    """The header and the (line number, cells) of a dataset's per-row list (hard-rows.tsv), read strictly: as bytes; only
    printable ASCII, TAB and LF, and no double quote; lines split on LF only; no column named twice; no cell longer than LIST_CELL
    characters; every terminal cell has ONE spelling, json.dumps(key, separators=(",", ":")) of a list of integers (compact, no
    blanks: a list with any other spelling is refused whole, by design); one line per (family, terminal)."""
    raw = Path(path).read_bytes()
    bad = LIST_BYTE.search(raw)
    if bad:
        raise ValueError(f"{path}: byte {raw[bad.start()]:#04x} at offset {bad.start()}: a per-row list holds only printable "
                         "ASCII, TAB and LF, and no double quote")
    lines = raw.decode("ascii").split("\n")
    if lines[-1] == "":
        lines.pop()
    if not lines:
        raise ValueError(f"{path}: empty")
    head = lines[0].split("\t")
    if len(set(head)) != len(head):
        raise ValueError(f"{path}: the header names a column twice")
    if "family" not in head or "terminal" not in head:
        raise ValueError(f"{path}: no columns family and terminal")
    family, terminal = head.index("family"), head.index("terminal")
    seen, rows = set(), []
    for number, line in enumerate(lines, 1):
        if any(len(cell) > LIST_CELL for cell in line.split("\t")):
            raise ValueError(f"{path}: line {number} has a cell longer than {LIST_CELL} characters (csv's field limit)")
    for number, line in enumerate(lines[1:], 2):
        cells = line.split("\t")
        if len(cells) != len(head):
            raise ValueError(f"{path}: line {number} has {len(cells)} cells, the header {len(head)}")
        try:
            key = json.loads(cells[terminal])
        except ValueError:
            key = None
        if (not isinstance(key, list) or not all(type(p) is int for p in key)
                or json.dumps(key, separators=(",", ":")) != cells[terminal]):
            raise ValueError(f"{path}: line {number}: terminal {cells[terminal]!r}: a key cell has one spelling, the compact "
                             "list of integers json.dumps(key, separators=(',', ':')) writes (no blanks); the list is "
                             "refused whole")
        pair = (cells[family], tuple(key))
        if pair in seen:
            raise ValueError(f"{path}: line {number}: a second line for {cells[family]} {cells[terminal]}")
        seen.add(pair)
        rows.append((number, cells))
    return head, rows


def check_masters(path, identity, family, terminals, d, slots=None, declaration=None):
    """The rows of a family; returns (terminals with rows, number of rows outside the bases). A row of a key outside every
    basis of the family is accepted only when the dataset's per-row list declares it (`declaration()`: its (family,
    terminal) pairs and the refusal's wording; a list given explicitly is parsed at once, a looked-up one at the first such row) and it has the family's arity (`slots`): RustRed takes a stored
    row by key for every terminal a reduction ends on (where no stored basis covers a request, the driver's own terminals)."""
    masters = read_json(path)
    keys_exactly(masters, ("schema", "digest", "library", "family", "rows"), path.name)
    if masters["schema"] != MASTERS_SCHEMA:
        raise ValueError(f"{path}: schema {masters['schema']!r}")
    if masters["library"] != identity or masters["family"] != family:
        raise ValueError(f"{path}: rows of {masters['family']} in another library, not of {family} in the index's")
    rows = set()
    outside = 0
    for row in masters["rows"]:
        keys_exactly(row, ("terminal", "dimension", "terms", "conditions", "outside"), f"{path}: row")
        if slots is not None:  # every row's key: a list of the family's arity, of integers (not true / false)
            check_powers(row["terminal"], slots, f"{path}: row")
        terminal = tuple(row["terminal"])
        if terminal in rows:
            raise ValueError(f"{path}: the terminal {list(terminal)} has two rows")
        if terminal not in terminals:
            declared, why = declaration() if declaration is not None else (frozenset(), "")
            if (family, terminal) not in declared or slots is None:
                raise ValueError(f"{path}: the terminal {list(terminal)} is not one of a basis{why}")
            check_powers(row["terminal"], slots, f"{path}: declared row outside the bases")
            outside += 1
        rows.add(terminal)
        for term in row["terms"]:
            keys_exactly(term, ("basis", "tag", "coefficient"), f"{path}: term")
            basis = term["basis"]
            if basis != "unit" and not (isinstance(basis, dict) and len(basis) == 1
                                        and ("master" in basis or "residual" in basis)):
                raise ValueError(f"{path}: basis {basis!r}")
            if isinstance(basis, dict) and "residual" in basis:
                keys_exactly(basis["residual"], ("id", "node", "key"), f"{path}: residual")
            check_fraction(term["coefficient"], "1", d, f"{path}: row of {list(terminal)}")
        for condition in row["conditions"]:
            check_fraction(condition, "1", d, f"{path}: condition of {list(terminal)}")
    return rows, outside


def check_result(path, entry, terminals, d):
    report = read_json(path)
    if report.get("schema") != REPORT_SCHEMA or report.get("status") != "ok":
        raise ValueError(f"{path}: not a finished reduction ({report.get('schema')!r}, {report.get('status')!r})")
    if report.get("digest") != entry["digest"]:
        raise ValueError(f"{path}: the result of {report.get('digest')}, not of {entry['digest']}")
    if report.get("terminals") != terminals:
        raise ValueError(f"{path}: its terminals are not those of its basis")
    # Results of a release are certified ones only: every value the reduction used carries the certificate (the
    # statistics of RustRed's report: `values` and `certified`, or `uncertified` 0). A result that records no
    # certification is not certified.
    statistics = report.get("statistics") if isinstance(report.get("statistics"), dict) else {}
    values, certified = statistics.get("values"), statistics.get("certified")
    uncertified = statistics.get("uncertified", 0)
    if type(values) is not int or values <= 0 or certified != values or uncertified != 0:
        raise ValueError(f"{path}: not certified at every value (statistics values {values!r}, certified "
                         f"{certified!r}, uncertified {uncertified!r}): only certified results are shipped")
    sums = report.get("sums", [])
    if len(sums) != entry["sums"]:
        raise ValueError(f"{path}: {len(sums)} sums, the index says {entry['sums']}")
    # The digest of the demand does not see the order of the sums: they are
    # labelled by their place in the demand.
    labels = [total.get("label") for total in sums]
    if labels != [str(index) for index in range(len(sums))]:
        raise ValueError(f"{path}: the sums are labelled {labels!r}, not in the order of the demand")
    for total in sums:
        if len(total["coefficients"]) != len(terminals):
            raise ValueError(f"{path}: sum {total['label']!r} has {len(total['coefficients'])} coefficients "
                             f"for {len(terminals)} terminals")
        for terminal, (numerator, denominator) in zip(terminals, total["coefficients"]):
            check_fraction(numerator, denominator, d, f"{path}: sum {total['label']!r}, terminal {terminal}")


def check(directory, identity=None, *, seed=None, declared=None, closures=None):
    """Check a directory of sweep data; returns {"families", "results", "files", "bytes", "rows_outside_bases"}.
    `declared`: the path of the revision's own per-row list (hard-rows.tsv), given explicitly, or a callable returning
    (that path or None, why there is none). A path given explicitly is read at once (strictly; a missing file is refused)
    and its reverse rules always apply; a callable (the area tool's lookup of an installed tree's revision) is called
    only when a row outside the bases is met. A masters row outside the bases is accepted only when the list declares it
    (routes_note ends with OUTSIDE_SUFFIX); once the list is read, a declared line for a family the data do not hold, on a
    terminal of a basis, or whose row the data do not hold, is refused: so a tree given another (a later) revision's list
    that declares rows it does not hold is refused."""
    lazy = {}

    def declaration():
        if "set" not in lazy:
            source, reason = declared() if callable(declared) else (declared, "")
            lazy["set"] = declared_outside(source) if source is not None else frozenset()
            lazy["why"] = (" and the dataset's per-row list does not declare it" if source is not None
                           else " and no per-row list declares it" + (f" ({reason})" if reason else ""))
        return lazy["set"], lazy["why"]

    decl = None
    if declared is not None and not callable(declared):
        declaration()  # an explicitly given list: read at once, the reverse rules below always run
        # the closed rows it declares and the closures file, checked BEFORE the tree is parsed (a list that needs the
        # closures file is refused at once)
        decl, _, _ = _closed_rows().check_closures(declared, closures)
    elif closures is not None:
        raise ValueError("a closures file is checked together with its per-row list (--declared)")

    outside_rows, family_terminals, family_rows = {}, {}, {}
    directory = Path(directory)
    d = random.Random(seed).randrange(1 << 20, PRIME)
    index = read_json(directory / INDEX)
    keys_exactly(index, ("schema", "library", "families", "results"), INDEX)
    if index["schema"] != DATA_SCHEMA:
        raise ValueError(f"{INDEX}: schema {index['schema']!r}, expected {DATA_SCHEMA!r}")
    if identity is not None and index["library"] != identity:
        raise ValueError(f"{INDEX}: bound to the library {index['library']!r}, not {identity!r}")
    listed = {INDEX}
    bases = {}
    for family in index["families"]:
        keys_exactly(family, ("family", "slots", "bases", "masters"), f"{INDEX}: family")
        if not HEX64.fullmatch(family["slots"]) or not family["bases"]:
            raise ValueError(f"{INDEX}: family {family['family']!r} has no slots digest or no basis")
        terminals = set()
        arities = set()
        for file in family["bases"]:
            keys_exactly(file, ("file", "digest"), f"{INDEX}: file")
            listed.add(plain(file["file"]))
            basis = check_basis(directory / file["file"], d)
            if basis["digest"] != file["digest"] or not HEX64.fullmatch(file["digest"]):
                raise ValueError(f"{file['file']}: digest {basis['digest']!r}, the index says {file['digest']!r}")
            if basis["family"]["name"] != family["family"]:
                raise ValueError(f"{file['file']}: a basis of {basis['family']['name']}")
            bases[file["digest"]] = (family["family"], basis["terminals"])
            terminals |= {tuple(terminal) for terminal in basis["terminals"]}
            arities.add(len(basis["family"]["slots"]))
        if len(arities) != 1:
            raise ValueError(f"{INDEX}: the bases of {family['family']} have arities {sorted(arities)}")
        family_terminals[family["family"]] = terminals
        covered = set()
        for file in family["masters"]:
            keys_exactly(file, ("file", "digest"), f"{INDEX}: file")
            listed.add(plain(file["file"]))
            rows, outside = check_masters(directory / file["file"], index["library"], family["family"], terminals, d,
                                          slots=next(iter(arities)), declaration=declaration)
            if outside:
                outside_rows[family["family"]] = outside_rows.get(family["family"], 0) + outside
            if not HEX64.fullmatch(file["digest"]) or read_json(directory / file["file"])["digest"] != file["digest"]:
                raise ValueError(f"{file['file']}: no content digest or another digest than the index's")
            if rows & covered:
                raise ValueError(f"{file['file']}: terminals with rows in another file too")
            covered |= rows
        family_rows[family["family"]] = covered
    for name, key in sorted(lazy.get("set", ())):  # the reverse rules: always for a list given explicitly, else once read
        if name not in family_terminals:
            raise ValueError(f"the per-row list declares a row outside the bases for {name}, a family the data do not hold")
        if key in family_terminals[name]:
            raise ValueError(f"{name}: the per-row list declares a row outside the bases for a terminal of a basis: "
                             f"{list(key)}")
        if key not in family_rows[name]:
            raise ValueError(f"{name}: the per-row list declares rows outside the bases that the data do not hold: "
                             f"{list(key)}")
    digests = set()
    for entry in index["results"]:
        keys_exactly(entry, ("digest", "family", "file", "sums", "basis"), f"{INDEX}: result")
        if not HEX64.fullmatch(entry["digest"]) or entry["digest"] in digests:
            raise ValueError(f"{INDEX}: result digest {entry['digest']!r} is malformed or repeated")
        digests.add(entry["digest"])
        if entry["basis"] not in bases or bases[entry["basis"]][0] != entry["family"]:
            raise ValueError(f"{entry['file']}: its basis is not one of {entry['family']}")
        listed.add(plain(entry["file"]))
        check_result(directory / entry["file"], entry, bases[entry["basis"]][1], d)
    actual = {path.relative_to(directory).as_posix() for path in directory.rglob("*") if path.is_file()}
    if any(path.is_symlink() for path in directory.rglob("*")):
        raise ValueError(f"{directory} contains a symlink")
    if actual != listed:
        raise ValueError(f"{directory}: files differ from its index (extra {sorted(actual - listed)[:3]}, "
                         f"missing {sorted(listed - actual)[:3]})")
    closed = _closed_rows().check_tree(directory, decl) if decl else 0  # the tree holds each declared closed row
    return {"families": [family["family"] for family in index["families"]],
            "results": len(index["results"]), "files": len(actual),
            "bytes": sum((directory / name).stat().st_size for name in actual),
            "rows_outside_bases": outside_rows, **({"closed_rows": closed} if closed else {})}


ADDITION_SCHEMA = "vakint.external-data.sweep-data-addition.v1"
CONTENT_FILE = "p-content.json"  # a p library's content digest (RustRed `p-package` of the frozen line writes one)
RECORD = re.compile(r"[0-9a-f]{64}")


def check_record(record, where):
    if not isinstance(record, dict) or set(record) != {"sha256", "bytes"} or not RECORD.fullmatch(str(record["sha256"])) \
            or type(record["bytes"]) is not int or record["bytes"] < 0:
        raise ValueError(f"{where}: {record!r} is not a sha256 and size record")


def validate_datasets(root):
    """The descriptions of sweep-data additions in `root/datasets/<revision>/` (INDEX.json of schema
    vakint.external-data.sweep-data-addition.v1): the records, the copy of the area manifest the addition writes and
    its `sweep_data` entries, the chain to the base revision's area manifest. Returns the revisions checked."""
    root, checked = Path(root), []
    for index_path in sorted((root / "datasets").glob("*/INDEX.json")):
        index = read_json(index_path)
        if index.get("schema") == REPLACEMENT_SCHEMA:
            checked.append(validate_replacement(root, index_path, index))
            continue
        if index.get("schema") != ADDITION_SCHEMA:
            continue
        revision = index_path.parent
        keys_exactly(index, ("schema", "base_revision", "base_release", "removed", "old", "new", "sweep_data"),
                     str(index_path))
        base = root / "datasets" / index["base_revision"]
        if not base.is_dir():
            raise ValueError(f"{index_path}: the base revision {index['base_revision']} is not described in datasets/")
        for side in ("old", "new"):
            for name, record in index[side].items():
                plain(name)
                check_record(record, f"{index_path}: {side} {name}")
        if index["removed"]:
            raise ValueError(f"{index_path}: an addition removes nothing")
        for name in ("manifest.json", "p_integral/manifest.json"):
            if name not in index["old"] or name not in index["new"]:
                raise ValueError(f"{index_path}: {name} must have an old and a new record")
        area_copy = revision / "p_integral-manifest.json"
        base_copy = base / "p_integral-manifest.json"
        for copy, record, what in ((area_copy, index["new"]["p_integral/manifest.json"], "new"),
                                   (base_copy, index["old"]["p_integral/manifest.json"], "old")):
            data_bytes = copy.read_bytes()
            if {"sha256": hashlib.sha256(data_bytes).hexdigest(), "bytes": len(data_bytes)} != record:
                raise ValueError(f"{copy}: not the {what} area manifest of {index_path}")
        area = json.loads(area_copy.read_text())
        entries = area.get("sweep_data")
        if not isinstance(entries, list) or not entries:
            raise ValueError(f"{area_copy}: no sweep_data entries")
        # A p library with a content digest (`p-content.json`) makes RustRed keep the terminal rows of every read of a
        # campaign result in the package directory (written there, also by production's second runs); the sweep data of
        # a release are bound to libraries without one.
        for library in area["libraries"]:
            if CONTENT_FILE in library.get("files", {}):
                raise ValueError(f"{area_copy}: the library {library['directory']} carries {CONTENT_FILE}: refused for "
                                 "sweep data (its rows would be written into every campaign package read)")
        added = {name for name in index["new"] if name not in index["old"]}
        listed = set()
        for entry in entries:
            if entry.get("schema") != DATA_SCHEMA:
                raise ValueError(f"{area_copy}: sweep data of schema {entry.get('schema')!r}")
            library = next((item for item in area["libraries"] if item["directory"] == entry.get("library")), None)
            if library is None or library["identity"] != entry.get("identity"):
                raise ValueError(f"{area_copy}: sweep data {entry.get('directory')} not bound to a listed library")
            for name, record in entry["files"].items():
                full = f"p_integral/{entry['directory']}/{plain(name)}"
                if index["new"].get(full) != record:
                    raise ValueError(f"{index_path}: {full} is not recorded as the area manifest lists it")
                listed.add(full)
        if listed != added:
            raise ValueError(f"{index_path}: added files differ from the sweep_data entries "
                             f"(extra {sorted(added - listed)[:3]}, missing {sorted(listed - added)[:3]})")
        keys_exactly(index["sweep_data"], ("directory", "index_sha256"), f"{index_path}: sweep_data")
        record = index["new"].get(f"{index['sweep_data']['directory']}/{INDEX}")
        if record is None or record["sha256"] != index["sweep_data"]["index_sha256"]:
            raise ValueError(f"{index_path}: sweep_data names an index the addition does not hold")
        for line in (revision / "SHA256SUMS").read_text().splitlines():
            digest, _, name = line.partition("  ")
            if not RECORD.fullmatch(digest) or not name or "/" in name:
                raise ValueError(f"{revision / 'SHA256SUMS'}: line {line!r}")
        if (revision / "learns").exists():
            validate_learns(revision)
        checked.append(revision.name)
    return checked


REPLACEMENT_SCHEMA = "vakint.external-data.sweep-data-replacement.v1"
MANIFESTS = ("manifest.json", "p_integral/manifest.json")


def area_data_records(area, where):
    """The data files an area manifest's `sweep_data` entries list, as `p_integral/<directory>/<name>` -> record."""
    records = {}
    for entry in area.get("sweep_data", []):
        for name, record in entry["files"].items():
            records[f"p_integral/{entry['directory']}/{plain(name)}"] = record
    return records


REPLACED_LIBRARY = "replaced_library_files"


def library_records(area):
    """The library files an area manifest lists, as `p_integral/<library directory>/<name>` -> record."""
    return {f"p_integral/{library['directory']}/{plain(name)}": record
            for library in area["libraries"] for name, record in library["files"].items()}


def library_heads(area):
    """An area manifest's library entries without their file lists (directory, schema, scope, identity)."""
    return [{key: value for key, value in library.items() if key != "files"} for library in area["libraries"]]


def validate_replacement(root, index_path, index):
    """A sweep-data release that REPLACES the data of an earlier one (INDEX.json of schema
    vakint.external-data.sweep-data-replacement.v1): `bases` = the published states its apply tool starts from (each a
    revision described in datasets/, with its two manifests and exactly the data files its area manifest lists), `new` =
    the two manifests and every data file after the apply, `removed` = the data files of the base revision that the
    release drops. Checked: the records, every base against its own description, the new area manifest's entries against
    `new`, `removed` against the base revision, the index the release names, the checksums, the learns. Returns the
    revision.

    A library file is part of such a release only when the release DECLARES it: `replaced_library_files` (optional) maps
    `p_integral/<library directory>/<name>` to {"old": record, "new": record}, a file of a library the area manifest
    lists, replaced by another of the same name (no file is added or removed). Each declared file is in `new` with its
    new record, the new area manifest lists it so, and every base's area manifest lists it with the old record (or, a
    base that already carries it, the new one). A base that is itself such a release records the file as its own area
    manifest lists it (a stage after one that replaced a library file declares the same file again). Every other library
    file, and every library entry's directory, schema, scope and identity, is the same in every base's area manifest and
    the new one; `new` and the bases record nothing else outside the sweep-data directory."""
    revision = index_path.parent
    keys_exactly(index, ("schema", "revision", "base_revision", "base_release", "bases", "removed", "new",
                         "sweep_data"), str(index_path), optional=(REPLACED_LIBRARY,))
    if index["revision"] != revision.name:
        raise ValueError(f"{index_path}: the revision {index['revision']!r} is not its directory's name")
    if index["base_revision"] not in index["bases"]:
        raise ValueError(f"{index_path}: the base revision {index['base_revision']} is not among the bases")
    keys_exactly(index["sweep_data"], ("directory", "index_sha256"), f"{index_path}: sweep_data")
    directory = index["sweep_data"]["directory"]
    declared = index.get(REPLACED_LIBRARY, {})
    if REPLACED_LIBRARY in index and (not isinstance(declared, dict) or not declared):
        raise ValueError(f"{index_path}: {REPLACED_LIBRARY} declares no file")
    for name, change in declared.items():
        where = f"{index_path}: {REPLACED_LIBRARY} {plain(name)}"
        keys_exactly(change, ("old", "new"), where)
        check_record(change["old"], f"{where} old")
        check_record(change["new"], f"{where} new")
        if change["old"] == change["new"]:
            raise ValueError(f"{where}: the old and the new record are the same")
        if name.startswith(directory + "/") or name in MANIFESTS:
            raise ValueError(f"{where}: not a library file")
        if index["new"].get(name) != change["new"]:
            raise ValueError(f"{where}: `new` does not record the file as declared")
    for side, files in [("new", index["new"])] + [(f"base {name}", files) for name, files in index["bases"].items()]:
        for name, record in files.items():
            plain(name)
            check_record(record, f"{index_path}: {side} {name}")
        for name in MANIFESTS:
            if name not in files:
                raise ValueError(f"{index_path}: {side} has no record of {name}")
        # a declared library file may be recorded by `new` and by a base that is itself a release declaring it (the stage
        # after one that replaced a library file declares the same file again); every base record of it is checked below
        stray = [name for name in files if name not in MANIFESTS and not name.startswith(directory + "/")
                 and name not in declared]
        if stray:
            raise ValueError(f"{index_path}: {side} records files outside {directory}: {stray[:3]}")
    area_copy = revision / "p_integral-manifest.json"
    if data_record(area_copy) != index["new"]["p_integral/manifest.json"]:
        raise ValueError(f"{area_copy}: not the new area manifest of {index_path}")
    area = json.loads(area_copy.read_text())
    new_library = library_records(area)
    for name, change in declared.items():
        if new_library.get(name) != change["new"]:
            raise ValueError(f"{area_copy}: does not list the declared library file {name} with its new record")
    for name, files in index["bases"].items():
        base = root / "datasets" / name
        if not base.is_dir():
            raise ValueError(f"{index_path}: the base {name} is not described in datasets/")
        copy = base / "p_integral-manifest.json"
        if data_record(copy) != files["p_integral/manifest.json"]:
            raise ValueError(f"{copy}: not the area manifest the base {name} of {index_path} records")
        base_area = read_json(copy)
        listed = area_data_records(base_area, str(copy))
        held = {key: value for key, value in files.items() if key not in MANIFESTS and key not in declared}
        if listed != held:
            raise ValueError(f"{index_path}: the base {name} records other data files than its area manifest lists")
        if library_heads(base_area) != library_heads(area):
            raise ValueError(f"{index_path}: the base {name} lists other libraries than the release")
        base_library = library_records(base_area)
        if set(base_library) != set(new_library):
            raise ValueError(f"{index_path}: the base {name}'s library has other files than the release's "
                             f"({sorted(set(base_library) ^ set(new_library))[:3]})")
        for file in declared:
            if file in files and files[file] != base_library.get(file):
                raise ValueError(f"{index_path}: the base {name} records the library file {file} otherwise than its "
                                 "area manifest lists it")
        for file, record in base_library.items():
            allowed = (declared[file]["old"], declared[file]["new"]) if file in declared else (new_library[file],)
            if record not in allowed:
                raise ValueError(f"{index_path}: the library file {file} of the base {name} is not the release's"
                                 + (" (nor the declared old file)" if file in declared else " and is not declared"))
    entries = area.get("sweep_data")
    if not isinstance(entries, list) or len(entries) != 1:
        raise ValueError(f"{area_copy}: exactly one sweep_data entry is written")
    for library in area["libraries"]:
        if CONTENT_FILE in library.get("files", {}):
            raise ValueError(f"{area_copy}: the library {library['directory']} carries {CONTENT_FILE}: refused for "
                             "sweep data (its rows would be written into every campaign package read)")
    entry = entries[0]
    if entry.get("schema") != DATA_SCHEMA:
        raise ValueError(f"{area_copy}: sweep data of schema {entry.get('schema')!r}")
    library = next((item for item in area["libraries"] if item["directory"] == entry.get("library")), None)
    if library is None or library["identity"] != entry.get("identity"):
        raise ValueError(f"{area_copy}: sweep data {entry.get('directory')} not bound to a listed library")
    if f"p_integral/{entry['directory']}" != directory:
        raise ValueError(f"{index_path}: sweep_data names {directory}, the area manifest {entry['directory']}")
    new_data = {key: value for key, value in index["new"].items() if key not in MANIFESTS and key not in declared}
    if area_data_records(area, str(area_copy)) != new_data:
        raise ValueError(f"{index_path}: the new data files differ from the sweep_data entry of {area_copy}")
    base_data = {key for key in index["bases"][index["base_revision"]] if key not in MANIFESTS and key not in declared}
    if index["removed"] != sorted(base_data - set(new_data)):
        raise ValueError(f"{index_path}: removed is not the base revision's data files the release drops")
    record = index["new"].get(f"{directory}/{INDEX}")
    if record is None or record["sha256"] != index["sweep_data"]["index_sha256"]:
        raise ValueError(f"{index_path}: sweep_data names an index the release does not hold")
    for line in (revision / "SHA256SUMS").read_text().splitlines():
        digest, _, name = line.partition("  ")
        if not RECORD.fullmatch(digest) or not name or "/" in name:
            raise ValueError(f"{revision / 'SHA256SUMS'}: line {line!r}")
    if (revision / "learns").exists():
        validate_learns(revision)
    return revision.name


def data_record(path):
    data_bytes = Path(path).read_bytes()
    return {"sha256": hashlib.sha256(data_bytes).hexdigest(), "bytes": len(data_bytes)}


LEARNS_SCHEMA = "vakint.external-data.p-sweep-learns.v1"
LEARN_SCHEMA = "vakint.external-data.p-sweep-learn.v1"
# Layouts of the sweep's lasting cache that RustRed's reader of structure format 2 reads (tools/install_learns.py).
LEARN_LAYOUTS = ("v4.1.1.1", "f2")
COMMIT = re.compile(r"[0-9a-f]{40}")


def validate_learns(revision):
    """`datasets/<revision>/learns/`: MANIFEST.json (schema vakint.external-data.p-sweep-learns.v1: one solver commit,
    one layout this release reads, one record per archive) and SHA256SUMS (exactly the archives the manifest records).
    An archive an earlier release hosts (`hosted_by`) keeps that release's name, sha256 and size, as its own description
    in datasets/ lists it: one manifest can list the complete set of several releases. Returns the number of archives. An archive of another format (another layout, another commit, another record
    schema) is refused."""
    directory = Path(revision) / "learns"
    manifest = read_json(directory / "MANIFEST.json")
    keys_exactly(manifest, ("schema", "revision", "library", "engine_commit", "layout", "reader", "install", "archives"),
                 f"{directory}/MANIFEST.json")
    if manifest["schema"] != LEARNS_SCHEMA or manifest["revision"] != Path(revision).name:
        raise ValueError(f"{directory}/MANIFEST.json: schema {manifest['schema']!r} or revision {manifest['revision']!r}")
    if manifest["layout"] not in LEARN_LAYOUTS or not COMMIT.fullmatch(manifest["engine_commit"]):
        raise ValueError(f"{directory}/MANIFEST.json: an archive set of another format (layout {manifest['layout']!r}, "
                         f"commit {manifest['engine_commit']!r}); this release reads {', '.join(LEARN_LAYOUTS)}")
    files, tags = {}, set()
    for record in manifest["archives"]:
        where = f"{directory}/MANIFEST.json: {record.get('tag')!r}"
        if record.get("schema") != LEARN_SCHEMA or record.get("tag") in tags:
            raise ValueError(f"{where}: record schema {record.get('schema')!r} or a repeated tag")
        tags.add(record["tag"])
        if record["layout"]["versions"] != manifest["layout"] or record["engine"]["rustred_commit"] != \
                manifest["engine_commit"]:
            raise ValueError(f"{where}: an archive of another format (layout {record['layout']['versions']!r}, commit "
                             f"{record['engine']['rustred_commit']!r})")
        for path, entry in record.get("shared", {}).items():
            plain(path)
            if not (isinstance(entry, list) and len(entry) == 5 and all(type(v) is int for v in entry[:4])
                    and RECORD.fullmatch(str(entry[4]))):
                raise ValueError(f"{where}: shared file {path!r}: {entry!r} is not [rank, dot_states, field_degree, "
                                 "fields, sha256]")
        archive = record["archive"]
        check_record({"sha256": archive["sha256"], "bytes": archive["bytes"]}, where)
        # An archive hosted by an earlier release (`hosted_by`: its release tag and revision) is listed with the name,
        # sha256 and size that release's own learns manifest gives it; absent: hosted by this release.
        host = archive.get("hosted_by")
        hosted = manifest["revision"]
        if host is not None:
            keys_exactly(host, ("release", "revision"), f"{where}: hosted_by")
            hosted = plain(host["revision"])
            if hosted != manifest["revision"]:
                other = Path(revision).parent / hosted / "learns" / "MANIFEST.json"
                if not other.is_file():
                    raise ValueError(f"{where}: hosted by {hosted}, whose learns are not described in datasets/")
                theirs = next((item for item in read_json(other)["archives"] if item.get("tag") == record["tag"]), None)
                if theirs is None or any(theirs["archive"].get(k) != archive[k] for k in ("file", "sha256", "bytes")):
                    raise ValueError(f"{where}: not the archive {hosted}'s learns manifest lists under this tag")
        name = plain(archive["file"])
        if "/" in name or name != f"{hosted}-learn-{record['tag']}.tar.zst" or name in files:
            raise ValueError(f"{where}: archive file {name!r}")
        files[name] = archive["sha256"]
    listed = {}
    for line in (directory / "SHA256SUMS").read_text().splitlines():
        digest, _, name = line.partition("  ")
        if not RECORD.fullmatch(digest) or not name:
            raise ValueError(f"{directory}/SHA256SUMS: line {line!r}")
        listed[name] = digest
    if listed != files:
        raise ValueError(f"{directory}/SHA256SUMS: not the archives of MANIFEST.json")
    return len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    checking = commands.add_parser("check")
    checking.add_argument("directory", type=Path)
    checking.add_argument("--identity")
    checking.add_argument("--declared", type=Path,
                          help="the revision's own per-row list (datasets/<revision>/hard-rows.tsv), read at once: its "
                               "lines whose routes_note ends with '; row outside the bases' declare rows outside the bases")
    checking.add_argument("--closures", type=Path,
                          help="the revision's own closures file (datasets/<revision>/closures.tsv), with --declared, when the "
                               "list declares closed rows")
    replacing = commands.add_parser("replaced")
    replacing.add_argument("older", type=Path, help="the older stage: an installed tree's root or its p_integral/p-sweep-1-5")
    replacing.add_argument("newer", type=Path, help="the newer stage: an installed tree's root or its p_integral/p-sweep-1-5")
    replacing.add_argument("--stage", required=True, help="the newer revision's stage name, as the closing clauses write it")
    replacing.add_argument("--declared", type=Path, required=True, help="the newer revision's per-row list")
    replacing.add_argument("--closures", type=Path, required=True, help="the newer revision's closures file")
    replacing.add_argument("--previous", type=Path, help="the older revision's per-row list (routes unchanged; its closed lines kept)")
    replacing.add_argument("--previous-closures", type=Path,
                           help="the older revision's closures file, required when the older list declares closed rows (the newer "
                                "closures file begins with it)")
    commands.add_parser("datasets")
    arguments = parser.parse_args()
    if arguments.command == "datasets":
        print(json.dumps({"sweep_data_additions": validate_datasets(Path(__file__).resolve().parents[1])}))
        return
    try:
        if arguments.command == "replaced":
            closed_rows = _closed_rows()
            report = closed_rows.replaced(sweep_directory(arguments.older), sweep_directory(arguments.newer),
                                          arguments.stage, arguments.declared, arguments.closures, arguments.previous,
                                          previous_closures=arguments.previous_closures)
        else:
            report = check(arguments.directory, arguments.identity, declared=arguments.declared, closures=arguments.closures)
    except (ValueError, OSError, ZeroDivisionError) as error:  # OSError: e.g. a missing --declared file (run from the checkout's top)
        hint = ("; a row outside the bases is accepted only with --declared <the revision's own hard-rows.tsv>"
                if "is not one of a basis" in str(error) and getattr(arguments, "declared", None) is None else "")
        print(f"REFUSED: {error}{hint}", file=sys.stderr)
        return 1
    print(json.dumps(report), flush=True)
    if arguments.command == "replaced":  # a short summary for the reader (the JSON line above is for programs)
        print(f"OK: {report['rows_compared']:,} rows compared, {report['closed']} closed in {report['stage']}", file=sys.stderr)
    else:
        print(f"OK: {len(report['families'])} families, {report['files']} files, {report['bytes']:,} bytes; rows outside the bases "
              f"{sum(report['rows_outside_bases'].values())}; closed rows {report.get('closed_rows', 0)}", file=sys.stderr)


def sweep_directory(path):
    """The sweep-data directory named by `path`: the directory itself when it holds INDEX.json (a p-sweep-1-5 directory), else
    `path`/p_integral/p-sweep-1-5 when that holds it (an installed tree's root); refused otherwise."""
    path = Path(path)
    for candidate in (path, path / "p_integral" / "p-sweep-1-5"):
        if (candidate / INDEX).is_file():
            index = read_json(candidate / INDEX)
            schema = index.get("schema") if isinstance(index, dict) else None
            if schema != DATA_SCHEMA:
                raise ValueError(f"{candidate / INDEX}: schema {schema!r}, not sweep data ({DATA_SCHEMA!r})")
            return candidate
    raise ValueError(f"{path}: neither a sweep-data directory (with {INDEX}) nor an installed tree's root (with p_integral/p-sweep-1-5/{INDEX})")


def _closed_rows():
    """The sibling module tools/closed_rows.py, also when this file runs under `python3 -I` (no script directory on sys.path)."""
    here = str(Path(__file__).resolve().parent)
    if here not in sys.path:
        sys.path.insert(0, here)
    import closed_rows
    return closed_rows


if __name__ == "__main__":
    sys.exit(main())

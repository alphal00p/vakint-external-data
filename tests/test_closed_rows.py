import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))  # the shared fixtures of test_sweep_data

import closed_rows  # noqa: E402
import data  # noqa: E402
import sweep_data  # noqa: E402
from test_sweep_data import IDENTITY, directory  # noqa: E402

KEY = "[1,1]"
RELATION = [{"basis": {"master": "b1"}, "tag": [], "coefficient": "(d-4)/(1)"},
            {"basis": "unit", "tag": [[1, -1]], "coefficient": "(2)/(1)"}]
MULTIPLE = {"coefficient": "(1)/(d-5)", "tag": [[2, 1]]}
CLOSED_TERMS = [{"basis": {"master": "b1"}, "tag": [], "coefficient": "(1)/(1)"},
                {"basis": {"master": "b1"}, "tag": [[2, 1]], "coefficient": "(-(d-4))/(d-5)"},
                {"basis": "unit", "tag": [[1, -1], [2, 1]], "coefficient": "(-2)/(d-5)"}]
NOTE = "partial: same tables at every level"
PROOF_BYTES = b"the relation vanishes exactly in d (test note)\n"
PROOF_CELL = "PROOF_NOTE.md sha256:" + __import__("hashlib").sha256(PROOF_BYTES).hexdigest()


class ClosedRowsTest(unittest.TestCase):
    """A closed row: the newer stage's row of KEY is the older one minus MULTIPLE x RELATION (a tag factor included)."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        self.old = directory(self.root / "old")
        self.new = directory(self.root / "new")
        self.edit_row(self.new, KEY, lambda row: row.update(terms=CLOSED_TERMS))
        self.old_ck, self.new_ck = (closed_rows.row_checksum(self.row(t, KEY)) for t in (self.old, self.new))

    def row(self, tree, key):
        return closed_rows.family_rows(tree, "P1L")[key]

    def edit_row(self, tree, key, change):
        path = tree / "P1L/masters.json"
        value = json.loads(path.read_text())
        change(next(r for r in value["rows"] if json.dumps(r["terminal"], separators=(",", ":")) == key))
        data.write_json(path, value)

    def write_list(self, note=None, check=None, shipped=None, key=KEY):
        clause = f"; closed in sw2j by R1: old {self.old_ck}, new {self.new_ck}"
        path = self.root / "hard-rows.tsv"
        path.write_text("release\tfamily\tterminal\troutes\troutes_note\tvalue_check\tshipped_row_checksum\n"
                        f"sw\tP1L\t{key}\t2\t{NOTE + '; ' + closed_rows.CLOSED_ITEM if note is None else note}\t"
                        f"{'two walks' + clause if check is None else check}\t{self.new_ck if shipped is None else shipped}\n"
                        f"sw\tP1L\t[2,1]\t2\t{NOTE}\ttwo walks\tffffffffffffffff\n")
        return path

    def write_closures(self, multiple=MULTIPLE, old=None, kind="closed", key=KEY, relation_line=True, proof=PROOF_CELL, stage="sw2j"):
        obj = json.dumps({"terms": RELATION}, separators=(",", ":"))
        lines = ["\t".join(closed_rows.CLOSURES_HEAD)]
        if relation_line:
            lines.append("\t".join(["relation", "R1", "-", "-", "sw2j", "-", "-", "-", obj, closed_rows.blake3_16(obj.encode()),
                                    proof]))
        if kind == "closed":
            lines.append("\t".join(["closed", "R1", "P1L", key, stage, json.dumps(multiple, separators=(",", ":")),
                                    old or self.old_ck, self.new_ck, "-", "-", "-"]))
        elif kind == "modulo":
            lines.append("\t".join(["modulo", "R1", "P1L", key, "sw2j", "-", "-", "-", "-", "-", "-"]))
        path = self.root / "closures.tsv"
        path.write_text("\n".join(lines) + "\n")
        return path

    def refused(self, text, call):
        with self.assertRaises(ValueError) as caught:
            call()
        self.assertIn(text, str(caught.exception))

    def replaced(self, declared=None, closures=None):
        return closed_rows.replaced(self.old, self.new, "sw2j", declared or self.write_list(), closures or self.write_closures())

    def test_a_declared_closure_passes(self):
        self.assertEqual(self.replaced()["closed"], 1)
        report = sweep_data.check(self.new, IDENTITY, declared=self.write_list(), closures=self.write_closures())
        self.assertEqual(report["closed_rows"], 1)

    def test_the_command_line_runs_isolated(self):
        # `python3 -I tools/sweep_data.py ...` (no script directory on sys.path) still finds tools/closed_rows.py
        import subprocess
        tool = str(Path(__file__).resolve().parents[1] / "tools" / "sweep_data.py")
        listed, closures = str(self.write_list()), str(self.write_closures())
        run = subprocess.run([sys.executable, "-I", tool, "check", str(self.new), "--identity", IDENTITY,
                              "--declared", listed, "--closures", closures], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout)["closed_rows"], 1)

    def test_replaced_takes_a_tree_root_or_its_sweep_directory(self):
        # the command line's OLDER / NEWER: an installed tree's root (p_integral/p-sweep-1-5 below it) or that directory itself
        import subprocess
        tool = str(Path(__file__).resolve().parents[1] / "tools" / "sweep_data.py")
        roots = {}
        for name, tree in (("old", self.old), ("new", self.new)):
            roots[name] = self.root / f"tree-{name}"
            shutil.copytree(tree, roots[name] / "p_integral" / "p-sweep-1-5")
        listed, closures = str(self.write_list()), str(self.write_closures())
        for older, newer in ((roots["old"], roots["new"]), (self.old, self.new), (roots["old"], self.new)):
            run = subprocess.run([sys.executable, "-I", tool, "replaced", str(older), str(newer), "--stage", "sw2j",
                                  "--declared", listed, "--closures", closures], capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(json.loads(run.stdout)["closed"], 1)
        run = subprocess.run([sys.executable, "-I", tool, "replaced", str(self.root), str(self.new), "--stage", "sw2j",
                              "--declared", listed, "--closures", closures], capture_output=True, text=True)
        self.assertEqual(run.returncode, 1)
        self.assertIn("neither a sweep-data directory", run.stderr)

    def test_an_undeclared_row_written_otherwise_is_refused(self):
        # the same parsed value, another compact JSON text (keys in another order; 1 written 1.0): not byte-identical
        path = self.new / "P1L/masters.json"
        value = json.loads(path.read_text())
        row = value["rows"][1]
        value["rows"][1] = {k: row[k] for k in reversed(list(row))}
        data.write_json(path, value)
        self.refused("changed without a closing clause naming sw2j", self.replaced)
        value["rows"][1] = dict(row, dimension=1.0)
        data.write_json(path, value)
        self.refused("changed without a closing clause naming sw2j", self.replaced)

    def test_the_identity_is_exact_not_modulo_a_prime(self):
        # a multiple off by 2^61-1 (the old check's modulus) agrees modulo that prime at every point; the exact check refuses it
        prime = (1 << 61) - 1
        off = dict(MULTIPLE, coefficient=f"(1+{prime})/(d-5)")
        old, new = self.row(self.old, KEY), self.row(self.new, KEY)
        self.assertTrue(closed_rows.identity_holds(old, new, MULTIPLE, RELATION, seed=1))
        self.assertFalse(closed_rows.identity_holds(old, new, off, RELATION, seed=1))
        a = closed_rows.term_values(old["terms"], 12345)
        b = closed_rows.term_values(new["terms"], 12345)
        r = closed_rows.term_values(RELATION, 12345, off)
        self.assertTrue(all((a.get(k, 0) - r.get(k, 0) - b.get(k, 0)) % prime == 0 for k in set(a) | set(b) | set(r)))

    def test_an_undeclared_change_is_refused(self):
        self.edit_row(self.new, "[2,1]", lambda row: row["terms"][0].update(coefficient="(-(d-2))/(1)"))
        self.refused("changed without a closing clause naming sw2j", self.replaced)

    def test_a_clause_on_a_row_the_older_stage_lacks_is_refused(self):
        fresh = directory(self.root / "fresh")  # the older tree's rows unchanged, plus a row of [1,3] the older tree lacks
        path = fresh / "P1L/masters.json"
        value = json.loads(path.read_text())
        extra = dict(self.row(self.new, KEY), terminal=[1, 3])
        value["rows"].append(extra)
        data.write_json(path, value)
        self.new, self.new_ck = fresh, closed_rows.row_checksum(extra)
        self.refused("rows the older tree does not hold", lambda: self.replaced(self.write_list(key="[1,3]"),
                                                                                  self.write_closures(key="[1,3]")))

    def test_a_second_clause_is_refused(self):
        clause = f"; closed in sw2j by R1: old {self.old_ck}, new {self.new_ck}"
        self.refused("a row is closed at most once", lambda: closed_rows.declarations(self.write_list(check="x" + clause + clause)))

    def test_the_literal_in_prose_is_refused(self):
        self.refused("does not END with the clause", lambda: closed_rows.declarations(
            self.write_list(check=f"x; closed in sw2j by R1: old {self.old_ck}, new {self.new_ck}; and more")))

    def test_a_wrong_checksum_is_refused(self):
        self.refused("does not have the declared old / new checksum", lambda: closed_rows.replaced(
            self.old, self.new, "sw2j", self.write_list(check=f"x; closed in sw2j by R1: old {'0' * 16}, new {self.new_ck}"),
            self.write_closures(old="0" * 16)))
        self.refused("not the line's shipped_row_checksum", lambda: closed_rows.declarations(self.write_list(shipped="1" * 16)))
        self.refused("no row with the declared new checksum", lambda: sweep_data.check(
            self.old, IDENTITY, declared=self.write_list(), closures=self.write_closures()))

    def test_a_multiple_that_breaks_the_identity_is_refused(self):
        self.refused("does not hold", lambda: self.replaced(closures=self.write_closures(
            multiple={"coefficient": "(2)/(d-5)", "tag": [[2, 1]]})))
        self.refused("does not hold", lambda: self.replaced(closures=self.write_closures(
            multiple={"coefficient": "(1)/(d-5)", "tag": []})))

    def test_the_item_and_the_clause_come_together(self):
        self.refused("come together", lambda: closed_rows.declarations(self.write_list(check="two walks")))
        self.refused("come together", lambda: closed_rows.declarations(self.write_list(note=NOTE)))
        both = f"{NOTE}; {closed_rows.MODULO_ITEM}; {closed_rows.CLOSED_ITEM}"
        self.refused("carries both", lambda: closed_rows.declarations(self.write_list(note=both)))
        self.refused("come together", lambda: closed_rows.declarations(self.write_list(note=f"{NOTE}; {closed_rows.MODULO_ITEM}")))
        self.refused("is not the last item", lambda: closed_rows.declarations(
            self.write_list(note=f"{NOTE}; {closed_rows.CLOSED_ITEM}; something")))
        outside = f"{NOTE}; {closed_rows.CLOSED_ITEM}{closed_rows.OUTSIDE_SUFFIX}"
        self.assertEqual(closed_rows.declarations(self.write_list(note=outside))[("P1L", KEY)]["kind"], "closed")

    def test_the_list_and_the_closures_file_agree(self):
        self.refused("give the stage's closures file", lambda: closed_rows.check_closures(self.write_list(), None))
        self.refused("not listed on an earlier line", lambda: closed_rows.read_closures(self.write_closures(relation_line=False)))
        self.refused("not so in the closures file", lambda: closed_rows.check_closures(self.write_list(), self.write_closures(kind=None)))
        modulo = self.write_list(note=f"{NOTE}; {closed_rows.MODULO_ITEM}", check="two walks")
        self.assertEqual(closed_rows.check_closures(modulo, self.write_closures(kind="modulo"))[0][("P1L", KEY)]["kind"], "modulo")
        plain = self.write_list(note=NOTE, check="two walks")
        self.refused("lines the list does not declare", lambda: closed_rows.check_closures(plain, self.write_closures()))

    def test_routes_stay_the_original_rows(self):
        previous = self.root / "previous.tsv"
        previous.write_text(f"release\tfamily\tterminal\troutes\nsw\tP1L\t{KEY}\t1\nsw\tP1L\t[2,1]\t2\n")
        self.refused("routes changed", lambda: closed_rows.replaced(self.old, self.new, "sw2j", self.write_list(),
                                                                    self.write_closures(), previous))


    def test_the_proof_cell_has_one_form_and_names_the_note(self):
        for cell in ("an exact proof (test)", "-", "PROOF_NOTE.md", "notes/PROOF_NOTE.md sha256:" + "0" * 64,
                     "PROOF_NOTE.md  sha256:" + "0" * 64, "PROOF_NOTE.md sha256:" + "0" * 63):
            self.refused("counts as no proof", lambda: closed_rows.read_closures(self.write_closures(proof=cell)))
        folder = self.root / "to-beta"
        folder.mkdir()
        (folder / "PROOF_NOTE.md").write_bytes(PROOF_BYTES)
        self.assertEqual(list(closed_rows.proof_files(self.write_closures(), folder)), ["PROOF_NOTE.md"])
        (folder / "PROOF_NOTE.md").write_bytes(PROOF_BYTES + b"edited")
        self.refused("not of sha256", lambda: closed_rows.proof_files(self.write_closures(), folder))

    def test_stage_tokens_are_sw2a_to_sw2z(self):
        self.refused("is not sw2a .. sw2z", lambda: closed_rows.read_closures(self.write_closures(stage="r6-sw2")))
        self.refused("does not END with the clause", lambda: closed_rows.declarations(
            self.write_list(check=f"x; closed in sw3a by R1: old {self.old_ck}, new {self.new_ck}")))

    def test_a_later_closures_file_begins_with_the_earlier(self):
        earlier = self.root / "earlier.tsv"
        earlier.write_bytes(self.write_closures(kind=None).read_bytes())
        self.assertEqual(closed_rows.cumulative(earlier, self.write_closures()), 1)
        self.refused("does not begin with", lambda: closed_rows.cumulative(self.write_closures(), earlier))


if __name__ == "__main__":
    unittest.main()

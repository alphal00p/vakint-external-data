import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import data  # noqa: E402
import p_integral_area  # noqa: E402
import sweep_data  # noqa: E402

IDENTITY = "p-library:scope=1-1:P_TEST=1"
BASIS = "ab" * 32
MASTERS = "cd" * 32
RESULT = "ef" * 32
SLOTS = {"name": "P1L", "loops": 1, "slots": [{"line": [1, 0]}, {"line": [1, 1]}]}


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    data.write_json(path, value)


def directory(root, identity=IDENTITY):
    """A directory of sweep data as `rustred tangent-sweep-data` writes it: one family with a basis (two terminals,
    one relation), its rows on the masters and one result."""
    terminals = [[1, 1], [2, 1]]
    write(root / "P1L/basis.json", {
        "schema": sweep_data.BASIS_SCHEMA, "digest": BASIS, "family": SLOTS, "top": [0, 1],
        "box": {"dotted": [[0, 3]], "rank_and_pinched": 2}, "terminals": terminals,
        "relations": [{"dropped": [3, 1], "terms": [[0, "(d-3)*(d-4)", "2"], [1, "1", "d-5"]]}]})
    write(root / "P1L/masters.json", {
        "schema": sweep_data.MASTERS_SCHEMA, "digest": MASTERS, "library": identity, "family": "P1L",
        "rows": [{"terminal": [1, 1], "dimension": 1, "conditions": [], "outside": [],
                  "terms": [{"basis": {"master": "b1"}, "tag": [], "coefficient": "(1)/(1)"}]},
                 {"terminal": [2, 1], "dimension": 1, "conditions": ["(d-3)/(1)"], "outside": [],
                  "terms": [{"basis": "unit", "tag": [[1, -1]], "coefficient": "(-(d-3))/(1)"}]}]})
    write(root / "P1L/results/efefefefefefefef.json", {
        "schema": sweep_data.REPORT_SCHEMA, "label": "uncertified-tangent-sweep", "status": "ok", "digest": RESULT,
        "demand_label": "x", "terminals": terminals, "statistics": {"values": 3, "certified": 3},
        "sums": [{"label": "0", "coefficients": [["2*d^3-25*d^2+101*d-132", "2"], ["d-3", "1"]]}]})
    write(root / sweep_data.INDEX, {
        "schema": sweep_data.DATA_SCHEMA, "library": identity,
        "families": [{"family": "P1L", "slots": "12" * 32, "bases": [{"file": "P1L/basis.json", "digest": BASIS}],
                      "masters": [{"file": "P1L/masters.json", "digest": MASTERS}]}],
        "results": [{"digest": RESULT, "family": "P1L", "file": "P1L/results/efefefefefefefef.json", "sums": 1,
                     "basis": BASIS}]})
    return root


def edit(path, change):
    value = json.loads(path.read_text())
    change(value)
    data.write_json(path, value)


class SweepDataTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        self.data = directory(self.root / "data")

    def refused(self, text):
        with self.assertRaises(ValueError) as caught:
            sweep_data.check(self.data, IDENTITY)
        self.assertIn(text, str(caught.exception))

    def test_a_directory_is_checked(self):
        report = sweep_data.check(self.data, IDENTITY)
        self.assertEqual((report["families"], report["results"], report["files"]), (["P1L"], 1, 4))

    def test_expressions_are_rational_functions_of_d(self):
        value = sweep_data.Expression("(2*d^3-25*d^2+101*d-132)/2").value(5)
        self.assertEqual(value, (250 - 625 + 505 - 132) * pow(2, -1, sweep_data.PRIME) % sweep_data.PRIME)
        self.assertEqual(sweep_data.Expression("-(d-3)^2").value(4), sweep_data.PRIME - 1)
        for bad in ("d*x", "d^d", "(d", "2**3", ""):
            with self.assertRaises(ValueError):
                sweep_data.Expression(bad).value(7)
        with self.assertRaises(ValueError):
            sweep_data.check_fraction("1", "d-d", 9, "here")

    def test_another_library_is_refused(self):
        with self.assertRaises(ValueError):
            sweep_data.check(self.data, "p-library:scope=1-1:P_TEST=2")

    def test_digests_and_references_must_agree(self):
        edit(self.data / "P1L/basis.json", lambda value: value.update(digest="00" * 32))
        self.refused("digest")

    def test_a_result_on_other_terminals_is_refused(self):
        edit(self.data / "P1L/results/efefefefefefefef.json",
             lambda value: value.update(terminals=[[1, 1], [1, 2]]))
        self.refused("terminals")

    def test_sums_out_of_the_order_of_the_demand_are_refused(self):
        edit(self.data / "P1L/results/efefefefefefefef.json",
             lambda value: value["sums"][0].update(label="1"))
        self.refused("not in the order of the demand")

    def test_a_bad_coefficient_is_refused(self):
        edit(self.data / "P1L/masters.json",
             lambda value: value["rows"][0]["terms"][0].update(coefficient="(1)/((d-2)-(d-2))"))
        self.refused("denominator")

    def test_a_relation_index_out_of_range_is_refused(self):
        edit(self.data / "P1L/basis.json",
             lambda value: value["relations"][0]["terms"].append([2, "1", "1"]))
        self.refused("names terminal 2")

    def outside_row(self, terminal):
        edit(self.data / "P1L/masters.json", lambda value: value["rows"].append(
            {"terminal": terminal, "dimension": 1, "conditions": [], "outside": [],
             "terms": [{"basis": {"master": "b1"}, "tag": [], "coefficient": "(d-4)/(2)"}]}))

    def rows_list(self, *lines, family="P1L"):
        """A per-row list: (terminal, routes_note[, family]) per line."""
        path = self.root / "hard-rows.tsv"
        path.write_text("release\tfamily\tterminal\troutes\troutes_note\n" + "".join(
            f"sw\t{(line[2] if len(line) > 2 else family)}\t{json.dumps(line[0], separators=(',', ':'))}\t2\t{line[1]}\n"
            for line in lines))
        return path

    OUTSIDE = "partial: same tables at every level; row outside the bases"

    def refused_with(self, declared, text):
        with self.assertRaises(ValueError) as caught:
            sweep_data.check(self.data, IDENTITY, declared=declared)
        self.assertIn(text, str(caught.exception))

    def test_a_declared_row_outside_the_bases_is_accepted(self):
        # RustRed takes a stored row by key for every terminal a reduction ends on (the driver's own where no stored
        # basis covers a request); the dataset's own per-row list declares such a row by the routes_note suffix
        self.outside_row([1, 3])
        report = sweep_data.check(self.data, IDENTITY,
                                  declared=self.rows_list(([1, 3], self.OUTSIDE), ([1, 1], "-")))
        self.assertEqual(report["rows_outside_bases"], {"P1L": 1})
        self.assertEqual(sweep_data.check(directory(self.root / "plain"), IDENTITY)["rows_outside_bases"], {})

    def test_an_undeclared_row_outside_the_bases_is_refused(self):
        self.outside_row([1, 3])
        self.refused("is not one of a basis")
        self.refused_with(self.rows_list(([1, 3], "partial: same tables at every level")), "is not one of a basis")
        self.refused_with(self.rows_list(([1, 4], self.OUTSIDE)), "does not declare it")

    def test_a_declared_row_outside_the_bases_of_another_arity_is_refused(self):
        self.outside_row([1, 3, 1])
        self.refused_with(self.rows_list(([1, 3, 1], self.OUTSIDE)), "is not a list of 2 powers")

    def test_the_suffix_on_a_terminal_of_a_basis_is_refused(self):
        self.outside_row([1, 3])
        self.refused_with(self.rows_list(([1, 3], self.OUTSIDE), ([2, 1], self.OUTSIDE)), "for a terminal of a basis")

    def test_a_declared_row_outside_the_bases_the_data_do_not_hold_is_refused(self):
        self.outside_row([1, 3])
        self.refused_with(self.rows_list(([1, 3], self.OUTSIDE), ([1, 5], self.OUTSIDE)), "that the data do not hold")

    def test_only_the_exact_suffix_declares(self):
        self.outside_row([1, 3])
        for note in ("row outside the bases; partial: same tables at every level",
                     "partial: same tables at every level; row outside the bases.", "partial: row outside the bases",
                     "partial: same tables at every level;row outside the bases",
                     "partial: same tables at every level; Row outside the bases",
                     "partial: same tables at every level; ROW OUTSIDE THE BASES"):
            self.refused_with(self.rows_list(([1, 3], note)), "is not one of a basis")

    def test_the_declaration_names_the_family(self):
        self.outside_row([1, 3])
        self.refused_with(self.rows_list(([1, 3], self.OUTSIDE, "P2L")), "does not declare it")

    def test_a_suffix_line_for_an_absent_family_is_refused(self):
        self.outside_row([1, 3])
        self.refused_with(self.rows_list(([1, 3], self.OUTSIDE), ([1, 1], self.OUTSIDE, "P2L")),
                          "a family the data do not hold")

    def test_a_list_without_routes_note_declares_nothing(self):
        path = self.root / "old-list.tsv"
        path.write_text("release\tfamily\tterminal\nsw\tP1L\t[1,3]\n")
        self.assertEqual(sweep_data.declared_outside(path), set())
        self.outside_row([1, 3])
        self.refused_with(path, "does not declare it")

    def test_a_list_given_explicitly_is_read_at_once(self):
        # no row outside the bases in the tree: an explicitly given list is still read, strictly
        path = self.root / "garbage.tsv"
        path.write_bytes(b"\xff\x00 not a list")
        self.refused_with(path, "a per-row list holds only printable ASCII")
        with self.assertRaises(OSError):
            sweep_data.check(self.data, IDENTITY, declared=self.root / "no-such-list.tsv")
        # a list that declares no row outside the bases: the tree is checked as without it
        report = sweep_data.check(self.data, IDENTITY, declared=self.rows_list(([1, 1], "-")))
        self.assertEqual(report["rows_outside_bases"], {})

    def test_an_older_tree_given_a_newer_list_is_refused(self):
        # the tree holds no row outside the bases; a later revision's list declares one: the reverse rule refuses it
        self.refused_with(self.rows_list(([1, 3], self.OUTSIDE)), "that the data do not hold")
        self.refused_with(self.rows_list(([2, 1], self.OUTSIDE)), "for a terminal of a basis")
        self.refused_with(self.rows_list(([1, 3], self.OUTSIDE, "P2L")), "a family the data do not hold")

    def test_a_looked_up_list_is_read_only_when_a_row_outside_the_bases_is_met(self):
        # the area tool's lookup of an installed tree's revision (a callable) stays lazy
        looked = []
        sweep_data.check(self.data, IDENTITY, declared=lambda: looked.append(1) or (None, "x"))
        self.assertEqual(looked, [])
        self.outside_row([1, 3])
        self.refused_with(lambda: (None, "no checkout"), "no per-row list declares it (no checkout)")

    def test_a_key_cell_with_blanks_is_refused_by_design(self):
        # K24: a key cell has ONE spelling, the compact list of integers; a list with any other spelling is refused whole,
        # even where a reader that removes blanks would read the same key
        path = self.root / "blanks.tsv"
        path.write_text("release\tfamily\tterminal\troutes\troutes_note\n"
                        f"sw\tP1L\t [1, 3] \t2\t{self.OUTSIDE}\n")
        with self.assertRaises(ValueError) as caught:
            sweep_data.declared_outside(path)
        self.assertIn("a key cell has one spelling", str(caught.exception))
        self.outside_row([1, 3])
        self.refused_with(path, "the list is refused whole")

    def test_a_cell_longer_than_csv_field_limit_is_refused(self):
        self.outside_row([1, 3])
        path = self.rows_list(([1, 3], self.OUTSIDE), ([1, 1], "x" * (sweep_data.LIST_CELL + 1)))
        self.refused_with(path, "longer than 131072 characters")

    def test_the_command_refuses_a_missing_list_in_one_line(self):
        command = [sys.executable, "-I", str(Path(sweep_data.__file__)), "check", str(self.data), "--declared",
                   str(self.root / "no-such-list.tsv")]
        done = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(done.returncode, 1)
        self.assertTrue(done.stderr.startswith("REFUSED: ") and "Traceback" not in done.stderr, done.stderr)
        self.assertEqual(done.stderr.count("\n"), 1)

    def test_every_row_key_is_a_list_of_integers(self):
        # a row of a basis terminal spelled [true, 1] is refused like any other key that is not of integers
        edit(self.data / "P1L/masters.json", lambda value: value["rows"][0].update(terminal=[True, 1]))
        self.refused("is not a list of 2 powers")

    def test_a_key_named_twice_is_refused(self):
        path = self.data / "P1L/masters.json"
        path.write_text(path.read_text().replace('"dimension": 1', '"terminal": [2, 2], "dimension": 1', 1))
        self.refused("an object names a key twice: ['terminal']")

    def test_the_list_reader_is_strict(self):
        head = "release\tfamily\tterminal\troutes\troutes_note\n"
        good = head + "sw\tP1L\t[1,3]\t2\tpartial: same tables at every level; row outside the bases\n"
        path = self.root / "strict.tsv"
        path.write_text(good)
        self.assertEqual(sweep_data.declared_outside(path), {("P1L", (1, 3))})
        for bad in (good.replace("partial", "partiel\u00e9"), good.replace("partial", "\"partial\""),
                    good.replace("\n", "\r\n"), head.replace("routes\t", "routes_note\t") + good.split("\n", 1)[1],
                    good.replace("[1,3]", "[1, 3]"), good.replace("[1,3]", "[true,3]"), good.replace("[1,3]", "[1.0,3]"),
                    good + good.split("\n", 1)[1]):
            path.write_bytes(bad.encode())
            with self.assertRaises(ValueError):
                sweep_data.declared_outside(path)

    def test_powers_are_integers(self):
        with self.assertRaises(ValueError):
            sweep_data.check_powers([1, True], 2, "here")

    def test_rows_of_another_library_are_refused(self):
        edit(self.data / "P1L/masters.json", lambda value: value.update(library="other"))
        self.refused("another library")

    def test_unlisted_files_are_refused(self):
        (self.data / "P1L/notes.txt").write_text("x")
        self.refused("files differ")

    def test_an_uncertified_result_is_refused(self):
        edit(self.data / "P1L/results/efefefefefefefef.json",
             lambda value: value["statistics"].update(certified=2))
        self.refused("not certified at every value")

    def test_a_result_that_records_no_certification_is_refused(self):
        edit(self.data / "P1L/results/efefefefefefefef.json", lambda value: value.pop("statistics"))
        self.refused("not certified at every value")
        edit(self.data / "P1L/results/efefefefefefefef.json",
             lambda value: value.update(statistics={"values": 3, "certified": 3, "uncertified": 1}))
        self.refused("not certified at every value")

    def test_a_result_without_a_digest_is_refused(self):
        edit(self.data / "P1L/results/efefefefefefefef.json", lambda value: value.pop("digest"))
        self.refused("the result of None")

    def test_rows_without_a_content_digest_are_refused(self):
        edit(self.data / "P1L/masters.json", lambda value: value.update(digest=""))
        edit(self.data / sweep_data.INDEX, lambda value: value["families"][0]["masters"][0].update(digest=""))
        self.refused("no content digest")


class AreaTest(unittest.TestCase):
    """The `sweep_data` key of the area: staged next to a listed library, validated with its content."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        data.write_json(self.root / "manifest.json", {"schema": "vakint.external-data.v1", "loop_packs": []})
        package = self.root / "package"
        package.mkdir()
        data.write_json(package / "library.json", {"schema": "rustred.p-owner-library.v1", "scope": [1, 1],
                                                   "identity": IDENTITY})
        p_integral_area.stage_library(package, root=self.root)
        self.data = directory(self.root / "data")

    def test_stage_and_validate(self):
        report = p_integral_area.stage_sweep_data(self.data, "p-library-1-1", root=self.root)
        self.assertEqual([sweep["directory"] for sweep in report.sweeps], ["p-sweep-1-1"])
        self.assertEqual(report.sweeps[0]["families"], ["P1L"])
        declared = json.loads((self.root / "p_integral/manifest.json").read_text())
        self.assertEqual(declared["files"], {})
        self.assertEqual(declared["sweep_data"][0]["identity"], IDENTITY)
        # The library is staged again: the sweep data stay listed.
        package = self.root / "package"
        p_integral_area.stage_library(package, root=self.root, replace=True)
        self.assertEqual(len(p_integral_area.validate(self.root).sweeps), 1)

    def outside_rows(self):
        """A row outside the basis in the data and the per-row list that declares it (the suffix)."""
        edit(self.data / "P1L/masters.json", lambda value: value["rows"].append(
            {"terminal": [1, 3], "dimension": 1, "conditions": [], "outside": [],
             "terms": [{"basis": {"master": "b1"}, "tag": [], "coefficient": "(d-4)/(2)"}]}))
        rows = self.root / "hard-rows.tsv"
        rows.write_text("release\tfamily\tterminal\troutes\troutes_note\n"
                        "sw\tP1L\t[1,3]\t2\tpartial: same tables at every level; row outside the bases\n")
        return rows

    def repository(self, area_manifest, rows):
        """A checkout holding one revision: its area manifest copy and its per-row list."""
        revision = self.root / "repo/datasets/rev-x"
        revision.mkdir(parents=True)
        shutil.copyfile(area_manifest, revision / "p_integral-manifest.json")
        shutil.copyfile(rows, revision / "hard-rows.tsv")
        return self.root / "repo"

    def test_an_installed_tree_whose_revision_the_repository_holds_is_accepted(self):
        rows = self.outside_rows()
        p_integral_area.stage_sweep_data(self.data, "p-library-1-1", root=self.root, declared=rows)
        repo = self.repository(self.root / "p_integral/manifest.json", rows)
        self.assertEqual(len(p_integral_area.validate(self.root, repository=repo).sweeps), 1)

    def test_an_installed_tree_without_its_revision_is_refused(self):
        rows = self.outside_rows()
        p_integral_area.stage_sweep_data(self.data, "p-library-1-1", root=self.root, declared=rows)
        other = self.root / "another-manifest.json"
        other.write_text("{}\n")
        for repo, why in ((self.repository(other, rows), "has the sha256"), (self.root / "nowhere", "outside a repository")):
            with self.assertRaises(ValueError) as caught:
                p_integral_area.validate(self.root, repository=repo)
            self.assertIn("a checkout of this repository that holds its revision", str(caught.exception))
            self.assertIn(why, str(caught.exception))

    def test_revisions_that_disagree_on_the_declaration_are_refused(self):
        rows = self.outside_rows()
        p_integral_area.stage_sweep_data(self.data, "p-library-1-1", root=self.root, declared=rows)
        repo = self.repository(self.root / "p_integral/manifest.json", rows)
        other = repo / "datasets/rev-y"
        other.mkdir()
        shutil.copyfile(self.root / "p_integral/manifest.json", other / "p_integral-manifest.json")
        (other / "hard-rows.tsv").write_text("release\tfamily\tterminal\troutes\troutes_note\nsw\tP1L\t[1,3]\t2\t-\n")
        with self.assertRaises(ValueError) as caught:
            p_integral_area.validate(self.root, repository=repo)
        self.assertIn("declare different rows outside the bases", str(caught.exception))

    def test_revisions_that_share_the_area_manifest_but_not_a_list_are_refused(self):
        rows = self.outside_rows()
        p_integral_area.stage_sweep_data(self.data, "p-library-1-1", root=self.root, declared=rows)
        repo = self.repository(self.root / "p_integral/manifest.json", rows)
        other = repo / "datasets/rev-y"
        other.mkdir()
        shutil.copyfile(self.root / "p_integral/manifest.json", other / "p_integral-manifest.json")
        with self.assertRaises(ValueError) as caught:
            p_integral_area.validate(self.root, repository=repo)
        self.assertIn("hold a per-row list", str(caught.exception))

    def test_rows_outside_the_bases_are_not_staged_without_their_declaration(self):
        self.outside_rows()
        with self.assertRaises(ValueError):
            p_integral_area.stage_sweep_data(self.data, "p-library-1-1", root=self.root)

    def test_damaged_or_unlisted_files_are_refused(self):
        p_integral_area.stage_sweep_data(self.data, "p-library-1-1", root=self.root)
        path = self.root / "p_integral/p-sweep-1-1/P1L/basis.json"
        path.write_text(path.read_text() + " ")
        with self.assertRaises(ValueError):
            p_integral_area.validate(self.root)

    def test_data_of_another_library_are_not_staged(self):
        other = directory(self.root / "other", identity="p-library:scope=1-1:P_TEST=2")
        with self.assertRaises(ValueError):
            p_integral_area.stage_sweep_data(other, "p-library-1-1", root=self.root)
        with self.assertRaises(ValueError):
            p_integral_area.stage_sweep_data(self.data, "p-library-1-2", root=self.root)

    def test_an_entry_bound_to_another_identity_is_refused(self):
        p_integral_area.stage_sweep_data(self.data, "p-library-1-1", root=self.root)
        manifest = self.root / "p_integral/manifest.json"
        edit(manifest, lambda value: value["sweep_data"][0].update(identity="p-library:scope=1-1:P_TEST=2"))
        root = json.loads((self.root / "manifest.json").read_text())
        root["p_integral"]["manifest_sha256"] = data.digest(manifest)
        data.write_json(self.root / "manifest.json", root)
        with self.assertRaises(ValueError):
            p_integral_area.validate(self.root)


class DatasetsTest(unittest.TestCase):
    """The description of a sweep-data addition in datasets/<revision>/."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        library = {"directory": "p-library-1-1", "schema": "rustred.p-owner-library.v1", "scope": [1, 1],
                   "identity": IDENTITY, "files": {"library.json": {"sha256": "aa" * 32, "bytes": 3}}}
        base = {"schema": "vakint.external-data.p-integral.v1", "libraries": [library], "files": {}}
        write(self.root / "datasets/base/p_integral-manifest.json", base)
        files = {"INDEX.json": {"sha256": "bb" * 32, "bytes": 10}, "P1L/basis.json": {"sha256": "cc" * 32, "bytes": 20}}
        area = dict(base, sweep_data=[{"directory": "p-sweep-1-1", "schema": sweep_data.DATA_SCHEMA,
                                       "library": "p-library-1-1", "identity": IDENTITY, "files": files}])
        revision = self.root / "datasets/rev"
        write(revision / "p_integral-manifest.json", area)
        (revision / "SHA256SUMS").write_text(f"{'dd' * 32}  rev-sweep-data.tar.gz\n")
        record = lambda path: data.file_record(path)
        new = {f"p_integral/p-sweep-1-1/{name}": value for name, value in files.items()}
        self.index = revision / "INDEX.json"
        write(self.index, {
            "schema": sweep_data.ADDITION_SCHEMA, "base_revision": "base", "base_release": "v0", "removed": [],
            "old": {"manifest.json": {"sha256": "ee" * 32, "bytes": 5},
                    "p_integral/manifest.json": record(self.root / "datasets/base/p_integral-manifest.json")},
            "new": {"manifest.json": {"sha256": "ff" * 32, "bytes": 5},
                    "p_integral/manifest.json": record(revision / "p_integral-manifest.json"), **new},
            "sweep_data": {"directory": "p_integral/p-sweep-1-1", "index_sha256": "bb" * 32}})

    def test_a_description_is_checked(self):
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev"])

    def test_a_file_the_area_lists_otherwise_is_refused(self):
        edit(self.index, lambda value: value["new"]["p_integral/p-sweep-1-1/P1L/basis.json"].update(bytes=21))
        with self.assertRaises(ValueError):
            sweep_data.validate_datasets(self.root)

    def test_another_base_area_manifest_is_refused(self):
        edit(self.root / "datasets/base/p_integral-manifest.json", lambda value: value.update(files={"x": 1}))
        with self.assertRaises(ValueError):
            sweep_data.validate_datasets(self.root)

    def test_other_descriptions_are_not_read(self):
        write(self.root / "datasets/other/INDEX.json", {"schema": "vakint.external-data.catalogue-correction.v1"})
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev"])

    def test_a_library_with_a_content_digest_is_refused(self):
        area = self.root / "datasets/rev/p_integral-manifest.json"
        edit(area, lambda value: value["libraries"][0]["files"].update({"p-content.json": {"sha256": "ab" * 32,
                                                                                            "bytes": 9}}))
        edit(self.index, lambda value: value["new"].update({"p_integral/manifest.json": data.file_record(area)}))
        with self.assertRaises(ValueError) as caught:
            sweep_data.validate_datasets(self.root)
        self.assertIn("p-content.json", str(caught.exception))

    def learns(self, **change):
        record = {"schema": sweep_data.LEARN_SCHEMA, "tag": "box_p1", "layout": {"versions": "v4.1.1.1"},
                  "engine": {"rustred_commit": "ab" * 20},
                  "archive": {"file": "rev-learn-box_p1.tar.zst", "sha256": "12" * 32, "bytes": 7}}
        manifest = {"schema": sweep_data.LEARNS_SCHEMA, "revision": "rev", "library": IDENTITY,
                    "engine_commit": "ab" * 20, "layout": "v4.1.1.1", "reader": "r", "install": "i",
                    "archives": [record]}
        manifest.update(change)
        write(self.root / "datasets/rev/learns/MANIFEST.json", manifest)
        (self.root / "datasets/rev/learns/SHA256SUMS").write_text(f"{'12' * 32}  rev-learn-box_p1.tar.zst\n")
        return self.root / "datasets/rev"

    def test_learns_are_checked(self):
        self.assertEqual(sweep_data.validate_learns(self.learns()), 1)
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev"])

    def test_learns_of_another_format_are_refused(self):
        for change in ({"layout": "v3.1.1.1"}, {"engine_commit": "cd" * 20}, {"schema": "other"}):
            revision = self.learns(**change)
            with self.assertRaises(ValueError):
                sweep_data.validate_learns(revision)
        revision = self.learns()
        (revision / "learns/SHA256SUMS").write_text(f"{'34' * 32}  rev-learn-box_p1.tar.zst\n")
        with self.assertRaises(ValueError):
            sweep_data.validate_learns(revision)


class ReplacementTest(DatasetsTest):
    """A release that replaces the sweep data of an earlier one (datasets/rev2 replaces rev, from rev or from base)."""

    def setUp(self):
        super().setUp()
        base_area = json.loads((self.root / "datasets/base/p_integral-manifest.json").read_text())
        files = {"INDEX.json": {"sha256": "b1" * 32, "bytes": 11}, "P1L/masters.json": {"sha256": "c1" * 32, "bytes": 30}}
        area = dict(base_area, sweep_data=[{"directory": "p-sweep-1-1", "schema": sweep_data.DATA_SCHEMA,
                                            "library": "p-library-1-1", "identity": IDENTITY, "files": files}])
        revision = self.root / "datasets/rev2"
        write(revision / "p_integral-manifest.json", area)
        (revision / "SHA256SUMS").write_text(f"{'d1' * 32}  rev2-sweep-data.tar.gz\n")
        rev = json.loads(self.index.read_text())
        rev_area = data.file_record(self.root / "datasets/rev/p_integral-manifest.json")
        base_record = data.file_record(self.root / "datasets/base/p_integral-manifest.json")
        rev_data = {name: value for name, value in rev["new"].items() if name.startswith("p_integral/p-sweep-1-1/")}
        self.replacement = revision / "INDEX.json"
        write(self.replacement, {
            "schema": sweep_data.REPLACEMENT_SCHEMA, "revision": "rev2", "base_revision": "rev", "base_release": "v1",
            "bases": {"rev": {"manifest.json": rev["new"]["manifest.json"], "p_integral/manifest.json": rev_area,
                              **rev_data},
                      "base": {"manifest.json": {"sha256": "ee" * 32, "bytes": 5}, "p_integral/manifest.json": base_record}},
            "removed": ["p_integral/p-sweep-1-1/P1L/basis.json"],
            "new": {"manifest.json": {"sha256": "f1" * 32, "bytes": 5},
                    "p_integral/manifest.json": data.file_record(revision / "p_integral-manifest.json"),
                    **{f"p_integral/p-sweep-1-1/{name}": value for name, value in files.items()}},
            "sweep_data": {"directory": "p_integral/p-sweep-1-1", "index_sha256": "b1" * 32}})

    def test_a_description_is_checked(self):
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev", "rev2"])

    def test_other_descriptions_are_not_read(self):
        write(self.root / "datasets/other/INDEX.json", {"schema": "vakint.external-data.catalogue-correction.v1"})
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev", "rev2"])

    def test_learns_are_checked(self):
        self.assertEqual(sweep_data.validate_learns(self.learns()), 1)
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev", "rev2"])

    def refused(self, change, text=None):
        edit(self.replacement, change)
        with self.assertRaises(ValueError) as caught:
            sweep_data.validate_datasets(self.root)
        if text:
            self.assertIn(text, str(caught.exception))

    def test_a_wrong_removed_list_is_refused(self):
        self.refused(lambda value: value.update(removed=[]), "removed")

    def test_a_base_file_its_description_does_not_list_is_refused(self):
        self.refused(lambda value: value["bases"]["rev"]["p_integral/p-sweep-1-1/P1L/basis.json"].update(bytes=99),
                     "base rev")

    def test_a_base_data_file_left_out_is_refused(self):
        self.refused(lambda value: value["bases"]["rev"].pop("p_integral/p-sweep-1-1/INDEX.json"), "base rev")

    def test_a_bare_base_with_data_files_is_refused(self):
        self.refused(lambda value: value["bases"]["base"].update(
            {"p_integral/p-sweep-1-1/INDEX.json": {"sha256": "bb" * 32, "bytes": 10}}), "base base")

    def test_new_files_the_area_does_not_list_are_refused(self):
        self.refused(lambda value: value["new"].update(
            {"p_integral/p-sweep-1-1/P1L/extra.json": {"sha256": "a1" * 32, "bytes": 1}}), "differ")

    def test_a_base_revision_not_among_the_bases_is_refused(self):
        self.refused(lambda value: value.update(base_revision="other"), "not among the bases")

    def test_an_undescribed_base_is_refused(self):
        self.refused(lambda value: value["bases"].update(ghost=value["bases"]["base"]), "not described")

    def test_another_index_is_refused(self):
        self.refused(lambda value: value["sweep_data"].update(index_sha256="b2" * 32), "index")

    def test_files_outside_the_directory_are_refused(self):
        self.refused(lambda value: value["new"].update({"p_integral/other/x": {"sha256": "a2" * 32, "bytes": 1}}),
                     "outside")

    def test_a_revision_named_otherwise_is_refused(self):
        self.refused(lambda value: value.update(revision="rev3"), "revision")

    LIBRARY_FILE = "p_integral/p-library-1-1/library.json"
    OLD = {"sha256": "aa" * 32, "bytes": 3}
    NEW = {"sha256": "a3" * 32, "bytes": 4}

    def replace_library_file(self, area_change=None, new=True, declaration=True):
        """rev2 replaces the library file library.json (old record OLD, new record NEW): its area manifest lists NEW
        (or `area_change` edits it), `new` records it, INDEX.json declares it."""
        area = self.root / "datasets/rev2/p_integral-manifest.json"
        edit(area, area_change or (lambda value: value["libraries"][0]["files"].update({"library.json": self.NEW})))

        def change(value):
            value["new"]["p_integral/manifest.json"] = data.file_record(area)
            if new:
                value["new"][self.LIBRARY_FILE] = self.NEW
            if declaration:
                value[sweep_data.REPLACED_LIBRARY] = {self.LIBRARY_FILE: {"old": self.OLD, "new": self.NEW}}
        edit(self.replacement, change)

    def test_a_declared_library_file_is_accepted(self):
        self.replace_library_file()
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev", "rev2"])

    def test_an_undeclared_library_file_is_refused(self):
        self.replace_library_file(declaration=False)
        self.refused(lambda value: None, "outside")

    def test_a_library_the_area_lists_otherwise_without_a_declaration_is_refused(self):
        self.replace_library_file(new=False, declaration=False)
        self.refused(lambda value: None, "not declared")

    def test_a_declaration_the_area_does_not_follow_is_refused(self):
        self.replace_library_file(area_change=lambda value: None)
        self.refused(lambda value: None, "does not list the declared library file")

    def test_a_declared_file_the_new_records_do_not_hold_is_refused(self):
        self.replace_library_file()
        self.refused(lambda value: value["new"][self.LIBRARY_FILE].update(bytes=5), "as declared")

    def test_a_declared_old_record_the_bases_do_not_hold_is_refused(self):
        self.replace_library_file()
        self.refused(lambda value: value[sweep_data.REPLACED_LIBRARY][self.LIBRARY_FILE]["old"].update(bytes=9),
                     "nor the declared old file")

    def test_an_added_library_file_is_refused(self):
        self.replace_library_file(area_change=lambda value: value["libraries"][0]["files"].update({"extra.json": self.NEW}))
        extra = "p_integral/p-library-1-1/extra.json"

        def change(value):
            value[sweep_data.REPLACED_LIBRARY] = {extra: {"old": self.OLD, "new": self.NEW}}
            value["new"][extra] = self.NEW
            value["new"].pop(self.LIBRARY_FILE)
        self.refused(change, "other files")

    def test_an_empty_or_idle_declaration_is_refused(self):
        self.replace_library_file()
        self.refused(lambda value: value.update({sweep_data.REPLACED_LIBRARY: {}}), "declares no file")
        self.refused(lambda value: value.update({sweep_data.REPLACED_LIBRARY: {
            self.LIBRARY_FILE: {"old": self.NEW, "new": self.NEW}}}), "same")

    def test_a_declared_sweep_data_file_is_refused(self):
        self.replace_library_file()
        name = "p_integral/p-sweep-1-1/INDEX.json"
        self.refused(lambda value: value[sweep_data.REPLACED_LIBRARY].update(
            {name: {"old": self.OLD, "new": value["new"][name]}}), "not a library file")

    def test_another_library_identity_is_refused(self):
        self.replace_library_file(area_change=lambda value: value["libraries"][0].update(
            identity="p-library:other", files={"library.json": self.NEW}))
        self.refused(lambda value: None, "other libraries")

    def test_a_base_that_carries_the_new_file_already_is_accepted(self):
        self.replace_library_file()
        area = self.root / "datasets/rev/p_integral-manifest.json"
        edit(area, lambda value: value["libraries"][0]["files"].update({"library.json": self.NEW}))
        edit(self.index, lambda value: value["new"].update({"p_integral/manifest.json": data.file_record(area)}))
        edit(self.replacement, lambda value: value["bases"]["rev"].update({"p_integral/manifest.json":
                                                                            data.file_record(area)}))
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev", "rev2"])

    def stage_after(self, declaration=True):
        """rev3 follows rev2, which replaced library.json: the same sweep data; its bases are rev2 (whose records hold the
        replaced file) and rev2's bases. With `declaration` it declares the same replacement again (its area manifest
        lists NEW); without, its area manifest lists OLD (built from the bare base) and nothing is declared."""
        self.replace_library_file()
        rev2 = json.loads(self.replacement.read_text())
        revision = self.root / "datasets/rev3"
        area = revision / "p_integral-manifest.json"
        write(area, json.loads((self.root / "datasets/rev2/p_integral-manifest.json").read_text()))
        if not declaration:
            edit(area, lambda value: value["libraries"][0]["files"].update({"library.json": self.OLD}))
        (revision / "SHA256SUMS").write_text(f"{'d2' * 32}  rev3-sweep-data.tar.gz\n")
        new = dict(rev2["new"], **{"manifest.json": {"sha256": "f2" * 32, "bytes": 5},
                                   "p_integral/manifest.json": data.file_record(area)})
        index = {"schema": sweep_data.REPLACEMENT_SCHEMA, "revision": "rev3", "base_revision": "rev2",
                 "base_release": "v2", "bases": {"rev2": rev2["new"], **rev2["bases"]}, "removed": [], "new": new,
                 "sweep_data": rev2["sweep_data"]}
        if declaration:
            index[sweep_data.REPLACED_LIBRARY] = rev2[sweep_data.REPLACED_LIBRARY]
        else:
            new.pop(self.LIBRARY_FILE)
        self.after = revision / "INDEX.json"
        write(self.after, index)

    def test_a_stage_after_a_replacement_that_declares_it_again_is_accepted(self):
        self.stage_after()
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev", "rev2", "rev3"])

    def test_a_stage_after_a_replacement_that_does_not_declare_it_is_refused(self):
        self.stage_after(declaration=False)
        with self.assertRaises(ValueError) as caught:
            sweep_data.validate_datasets(self.root)
        self.assertIn("base rev2 records files outside", str(caught.exception))

    def test_a_base_recording_a_declared_file_otherwise_than_its_area_is_refused(self):
        self.stage_after()
        edit(self.after, lambda value: value["bases"]["rev2"].update({self.LIBRARY_FILE: self.OLD}))
        with self.assertRaises(ValueError) as caught:
            sweep_data.validate_datasets(self.root)
        self.assertIn("otherwise than its area manifest", str(caught.exception))

    def complete_learns(self, change=None):
        """rev2's learns: ONE manifest listing rev's archive (hosted by rev's release) and rev2's own new archive."""
        self.learns()
        theirs = json.loads((self.root / "datasets/rev/learns/MANIFEST.json").read_text())["archives"][0]
        hosted = json.loads(json.dumps(theirs))
        hosted["archive"]["hosted_by"] = {"release": "data-rev", "revision": "rev"}
        own = json.loads(json.dumps(theirs))
        own.update(tag="box_p2")
        own["archive"].update(file="rev2-learn-box_p2.tar.zst", sha256="34" * 32,
                              hosted_by={"release": "data-rev2", "revision": "rev2"})
        manifest = {"schema": sweep_data.LEARNS_SCHEMA, "revision": "rev2", "library": IDENTITY,
                    "engine_commit": "ab" * 20, "layout": "v4.1.1.1", "reader": "r", "install": "i",
                    "archives": [hosted, own]}
        if change:
            change(manifest)
        directory = self.root / "datasets/rev2/learns"
        write(directory / "MANIFEST.json", manifest)
        (directory / "SHA256SUMS").write_text("".join(f"{r['archive']['sha256']}  {r['archive']['file']}\n"
                                                      for r in manifest["archives"]))
        return self.root / "datasets/rev2"

    def test_one_manifest_lists_archives_of_two_releases(self):
        self.assertEqual(sweep_data.validate_learns(self.complete_learns()), 2)
        self.assertEqual(sweep_data.validate_datasets(self.root), ["rev", "rev2"])

    def test_a_hosted_archive_of_other_bytes_is_refused(self):
        revision = self.complete_learns(lambda m: m["archives"][0]["archive"].update(sha256="56" * 32))
        with self.assertRaises(ValueError) as caught:
            sweep_data.validate_learns(revision)
        self.assertIn("not the archive", str(caught.exception))

    def test_an_archive_hosted_by_an_undescribed_release_is_refused(self):
        revision = self.complete_learns(lambda m: m["archives"][0]["archive"]["hosted_by"].update(revision="ghost"))
        with self.assertRaises(ValueError) as caught:
            sweep_data.validate_learns(revision)
        self.assertIn("not described", str(caught.exception))

    def test_an_archive_named_after_another_release_is_refused(self):
        revision = self.complete_learns(lambda m: m["archives"][1]["archive"].update(file="rev-learn-box_p2.tar.zst"))
        with self.assertRaises(ValueError) as caught:
            sweep_data.validate_learns(revision)
        self.assertIn("archive file", str(caught.exception))


if __name__ == "__main__":
    unittest.main()

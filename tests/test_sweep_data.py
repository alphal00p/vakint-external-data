import json
import shutil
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


if __name__ == "__main__":
    unittest.main()

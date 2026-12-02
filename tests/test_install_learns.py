import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "tools" / "install_learns.py"
COMMIT = "ab" * 20
LAYOUT = "v4.1.1.1"
FAMILY = "Pfam_e1-0123456789abcdef"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


@unittest.skipUnless(shutil.which("tar") and shutil.which("zstd"), "needs GNU tar with zstd")
class InstallLearnsTest(unittest.TestCase):
    """Two boxes of one family hold a structure file of one name with other content: the larger box's file is installed,
    whatever the order of the archives and of the install runs."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        self.archives = self.root / "archives"
        self.archives.mkdir()
        self.records = [self.archive("small", rank=5, shared=b"small box", own={"structures/only-small.structure": b"s"}),
                        self.archive("large", rank=7, shared=b"large box", own={"structures/only-large.structure": b"l"})]

    def archive(self, tag, rank, shared, own):
        tree = self.root / f"tree-{tag}"
        files = {"structures/sector-3fff.structure": shared, f"learn/{tag}.json": b"{}", **own}
        for name, data in files.items():
            path = tree / LAYOUT / FAMILY / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        name = f"rev-learn-{tag}.tar.zst"
        subprocess.run(["tar", "--zstd", "-cf", str(self.archives / name), "-C", str(tree), LAYOUT], check=True)
        data = (self.archives / name).read_bytes()
        return {"schema": "vakint.external-data.p-sweep-learn.v1", "tag": tag, "engine": {"rustred_commit": COMMIT},
                "layout": {"versions": LAYOUT, "family_directory": FAMILY},
                "archive": {"file": name, "bytes": len(data), "sha256": sha256(data)},
                "shared": {"structures/sector-3fff.structure": [rank, 1, 2, 10, sha256(shared)]}}

    def manifest(self, records):
        path = self.root / f"manifest-{len(list(self.root.glob('manifest-*')))}.json"
        path.write_text(json.dumps({"schema": "vakint.external-data.p-sweep-learns.v1", "layout": LAYOUT,
                                    "engine_commit": COMMIT, "archives": records}))
        return path

    def install(self, root, *runs):
        for records in runs:
            subprocess.run([sys.executable, "-I", str(TOOL), str(self.manifest(records)), str(self.archives), str(root)],
                           check=True, capture_output=True)
        return {str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()
                and p.name != "installed.json"}

    def test_the_larger_box_wins_in_every_order(self):
        small, large = self.records
        trees = [self.install(self.root / "a", [small, large]), self.install(self.root / "b", [large, small]),
                 self.install(self.root / "c", [small], [large]), self.install(self.root / "d", [large], [small])]
        for tree in trees:
            self.assertEqual(tree[f"{LAYOUT}/{FAMILY}/structures/sector-3fff.structure"], b"large box")
            self.assertEqual(tree, trees[0])

    def test_an_archive_of_another_layout_is_refused(self):
        small, _ = self.records
        bad = dict(small, layout={"versions": "f3", "family_directory": FAMILY})
        result = subprocess.run([sys.executable, "-I", str(TOOL), str(self.manifest([bad])), str(self.archives),
                                 str(self.root / "x")], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("another format", result.stderr)
        self.assertFalse((self.root / "x").exists())


if __name__ == "__main__":
    unittest.main()

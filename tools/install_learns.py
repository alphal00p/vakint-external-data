#!/usr/bin/env python3
"""install_learns.py MANIFEST ARCHIVES [CACHE_ROOT] [--check]: install the learns (structures and plans) of the tangent-field
sweep that a release ships, one archive per box, into the lasting cache of vakint's sweep.

MANIFEST is the release's learns manifest (schema vakint.external-data.p-sweep-learns.v1, `datasets/<revision>/learns/
MANIFEST.json`, also a release asset); ARCHIVES the directory holding the downloaded archives (absent ones are reported
and skipped). CACHE_ROOT is the root of the lasting cache: by default `<vakint cache directory>/p_sweep`, where the vakint
cache directory is $VAKINT_CACHE_DIR, else $XDG_CACHE_HOME/vakint, else $HOME/.cache/vakint (a program that sets
vakint's ordered-cache directory uses `<that directory>/p_sweep`: give it here). The archives unpack below the root in
the layout RustRed reads (`<layout>/<family>-<slots>/{structures,requests,learn}`).

Boxes of one top presentation (a row box and a six-loop box, for example) share a family directory, and a structure file
of one name can differ between them. The manifest lists, per archive, the files it shares with another archive of its
family (`shared`: rank, dot states, field degree, fields, sha256 from the file's header). Of these the installer keeps,
whatever the order of the archives and of the install runs, the file of the largest (rank, dot states, field degree,
fields), and on equal keys the one with the larger sha256; what it installed is recorded in
`<layout>/<family>/learn/installed.json`, so archives installed in a later run are decided against the earlier ones.
Every other file is the same in every archive that has it.

Every archive is checked before anything is written: its size and sha256 against the manifest, its members inside
`<layout>/<family directory>/` (regular files and directories only), its layout and solver commit those of the
manifest; a layout this tool does not know (an archive of another format) is refused. --check writes nothing. Needs
python3 and GNU tar with zstd (`tar --zstd`).

A manifest may list archives that an earlier release hosts (`hosted_by` of an archive: that release's tag and
revision; the archive keeps its name, sha256 and size). Put the archives of every release it names in one directory:
the larger box's file of a shared structure is decided among the archives present in a run and what earlier runs
under the same manifest installed, so run it once with all of them present (an archive left out is named with the
release that hosts it). Such a run also corrects a cache installed earlier from another manifest."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile

SCHEMA = "vakint.external-data.p-sweep-learns.v1"
RECORD_SCHEMA = "vakint.external-data.p-sweep-learn.v1"
# Layouts of the lasting cache that RustRed's reader of structure format 2 reads: `v4.1.1.1` (format 1, read in place)
# and `f2` (format 2).
LAYOUTS = ("v4.1.1.1", "f2")
RECORD = "installed.json"


def refuse(message):
    sys.exit(f"refused, nothing written: {message}")


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def default_root():
    for name, suffix in (("VAKINT_CACHE_DIR", ()), ("XDG_CACHE_HOME", ("vakint",)), ("HOME", (".cache", "vakint"))):
        value = os.environ.get(name)
        if value:
            return os.path.join(value, *suffix, "p_sweep")
    refuse("no cache root: give one, or set VAKINT_CACHE_DIR")


def plain(name):
    if not name or name.startswith("/") or "\\" in name or any(part in ("", ".", "..") for part in name.split("/")):
        refuse(f"{name!r} is not a plain file name")
    return name


def members(path):
    listing = subprocess.run(["tar", "--zstd", "-tvf", path], capture_output=True, text=True)
    if listing.returncode != 0:
        refuse(f"{path}: not a zstd tar archive ({listing.stderr.strip()[:200]})")
    for line in listing.stdout.splitlines():
        yield line[0], line.split()[-1]


def check_archive(path, record, manifest):
    if os.path.getsize(path) != record["archive"]["bytes"] or sha256(path) != record["archive"]["sha256"]:
        refuse(f"{path}: size or sha256 differs from the manifest")
    layout = record["layout"]["versions"]
    if layout != manifest["layout"] or layout not in LAYOUTS:
        refuse(f"{path}: an archive of another format (layout {layout!r}; this release reads {manifest['layout']!r})")
    if record["engine"]["rustred_commit"] != manifest["engine_commit"]:
        refuse(f"{path}: made by RustRed {record['engine']['rustred_commit']}, the release's learns by "
               f"{manifest['engine_commit']}")
    prefix = f"{layout}/{record['layout']['family_directory']}"
    names = set()
    for kind, name in members(path):
        inside = name.rstrip("/") in (layout, prefix) or name.startswith(prefix + "/")
        if kind not in "-d" or not inside or ".." in name.split("/"):
            refuse(f"{path}: member {name!r} (type {kind!r}) outside {prefix}/ or not a file or directory")
        if kind == "-":
            names.add(name[len(prefix) + 1:])
    for shared in record.get("shared", {}):
        if shared not in names:
            refuse(f"{path}: the manifest names the shared file {shared!r}, the archive does not hold it")
    return len(names)


def key(entry):
    """The order of two versions of one structure file: the larger box wins (rank, then dot states, field degree, number
    of fields), the sha256 decides equal keys (the same choice in every order)."""
    rank, states, degree, fields, digest = entry
    return (rank, states, degree, fields, digest)


def main(arguments):
    check = "--check" in arguments
    arguments = [a for a in arguments if a != "--check"]
    if len(arguments) not in (2, 3):
        sys.exit(__doc__)
    manifest_path, archives = arguments[0], arguments[1]
    root = arguments[2] if len(arguments) == 3 else default_root()
    with open(manifest_path) as stream:
        manifest = json.load(stream)
    if manifest.get("schema") != SCHEMA:
        refuse(f"{manifest_path}: schema {manifest.get('schema')!r}, expected {SCHEMA!r}")
    if manifest.get("layout") not in LAYOUTS:
        refuse(f"{manifest_path}: layout {manifest.get('layout')!r} is not one this tool reads ({', '.join(LAYOUTS)})")
    present, absent, files = [], [], 0
    for record in manifest["archives"]:
        if record.get("schema") != RECORD_SCHEMA:
            refuse(f"{record.get('tag')}: record schema {record.get('schema')!r}")
        path = os.path.join(archives, plain(record["archive"]["file"]))
        if not os.path.isfile(path):
            host = record["archive"].get("hosted_by", {}).get("release")
            absent.append(record["tag"] + (f" (an asset of {host})" if host else ""))
            continue
        files += check_archive(path, record, manifest)
        present.append((record, path))
    print(f"{len(present)} archives checked ({files} files), {len(absent)} not in {archives}"
          + (f": {' '.join(absent)}" if absent else ""))
    # The winner of every shared file: the archives of this run and what earlier runs installed.
    winners = {}
    for record, _ in present:
        family = f"{manifest['layout']}/{record['layout']['family_directory']}"
        for name, entry in record.get("shared", {}).items():
            candidate = (key(entry), record["tag"])
            current = winners.get((family, name))
            if current is None or candidate[0] > current[0]:
                winners[(family, name)] = candidate
    earlier = {}
    for family in {family for family, _ in winners}:
        path = os.path.join(root, family, "learn", RECORD)
        if os.path.isfile(path):
            with open(path) as stream:
                earlier[family] = json.load(stream)
            for name, value in earlier[family].get("files", {}).items():
                candidate = (tuple(value["key"]), value["tag"])
                current = winners.get((family, name))
                if current is None or candidate[0] > current[0]:
                    winners[(family, name)] = candidate
    replaced = sum(1 for (family, name), (_, tag) in winners.items()
                   if family in earlier and earlier[family].get("files", {}).get(name, {}).get("tag") not in (None, tag))
    print(f"{len(winners)} shared structure files decided by the larger box ({replaced} replace an earlier install)")
    if check or not present:
        return
    os.makedirs(root, exist_ok=True)
    for record, path in present:
        family = f"{manifest['layout']}/{record['layout']['family_directory']}"
        losing = sorted(f"{family}/{name}" for name in record.get("shared", {})
                        if winners[(family, name)][1] != record["tag"])
        with tempfile.NamedTemporaryFile("w", suffix=".exclude", delete=False) as stream:
            stream.write("".join(f"{name}\n" for name in losing))
            exclude = stream.name
        try:
            subprocess.run(["tar", "--zstd", "-xf", path, "-C", root, "--overwrite", "--no-same-owner",
                            "--no-wildcards", "-X", exclude], check=True)
        finally:
            os.unlink(exclude)
    for family in sorted({family for family, _ in winners}):
        record_path = os.path.join(root, family, "learn", RECORD)
        files = dict(earlier.get(family, {}).get("files", {}))
        for (owner, name), (value, tag) in winners.items():
            if owner == family:
                files[name] = {"key": list(value), "tag": tag}
        os.makedirs(os.path.dirname(record_path), exist_ok=True)
        with open(record_path + ".new", "w") as stream:
            json.dump({"schema": "vakint.external-data.p-sweep-learns-installed.v1", "files": files}, stream,
                      indent=1, sort_keys=True)
        os.replace(record_path + ".new", record_path)
    print(f"installed {len(present)} archives into {root} (layout {manifest['layout']}, RustRed "
          f"{manifest['engine_commit'][:12]})")


if __name__ == "__main__":
    main(sys.argv[1:])

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
REFERENCES = {
    "wikipedia-llmprv": "llmprod.md",
    "wikipedia-llmprvobj": "source-verification.md",
}


def write_zip(name, files):
    target = DIST / f"{name}.zip"
    with ZipFile(target, "w") as archive:
        for path, content in files.items():
            archive.writestr(ZipInfo(path), content, compress_type=ZIP_DEFLATED)

    with ZipFile(target) as archive:
        if archive.namelist() != list(files) or any(
            archive.read(path) != content for path, content in files.items()
        ):
            raise ValueError(f"The contents of {target} do not match the source files.")
    print(f"{target.name}: {len(files)} files")


def main():
    DIST.mkdir(exist_ok=True)
    bundle = {}
    for skill, reference in REFERENCES.items():
        files = {
            f"{skill}/{path}": (ROOT / "skills" / skill / path).read_bytes()
            for path in ("SKILL.md", f"references/{reference}", "evals/evals.json")
        }
        write_zip(skill, files)
        bundle.update({f".agents/skills/{path}": data for path, data in files.items()})
    write_zip("presumptive-removal-skill", bundle)


if __name__ == "__main__":
    main()

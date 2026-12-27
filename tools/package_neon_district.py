"""Package NEON DISTRICT with its two shared typefaces and their OFL licences."""
import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path


def package(out: Path) -> Path:
    root = Path(__file__).resolve().parent.parent
    folder = root / "neon-district"
    manifest = folder / "skin.json"
    spec = json.loads(manifest.read_text(encoding="utf-8"))
    if spec.get("sharedFont") != "gabarito-space-mono":
        raise ValueError("Expected NEON DISTRICT to use Gabarito and Space Mono")
    files = {"skin.json": manifest}
    for shader in (folder / "shaders").glob("*.agsl"):
        files[shader.relative_to(folder).as_posix()] = shader
    for owner, face, licence in (("papercut", "Gabarito-SemiBold.ttf", "OFL-Gabarito.txt"),
                                 ("pop-cast", "SpaceMono-Bold.ttf", "OFL-SpaceMono.txt")):
        for name in (face, licence):
            files[f"fonts/{name}"] = root / owner / "fonts" / name

    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as bundle:
        for name, path in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            bundle.writestr(info, path.read_bytes())
    digest = hashlib.sha256(data.getvalue()).hexdigest()[:12]
    out.mkdir(parents=True, exist_ok=True)
    archive = out / f"neon-district-{spec['version']}-{digest}.lwp"
    archive.write_bytes(data.getvalue())
    return archive


if __name__ == "__main__":
    print(package(Path(sys.argv[1] if len(sys.argv) > 1 else "dist")))

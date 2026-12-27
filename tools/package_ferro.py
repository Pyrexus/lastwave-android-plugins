"""Package FERRO with the repository's Familjen Grotesk font and licence."""
import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path


def package(out: Path) -> Path:
    root = Path(__file__).resolve().parent.parent
    folder = root / "ferro"
    manifest = folder / "skin.json"
    spec = json.loads(manifest.read_text(encoding="utf-8"))
    font = "fonts/FamiljenGrotesk-SemiBold.ttf"
    if spec.get("sharedFont") != "familjen-grotesk" or spec["theme"]["font"] != font:
        raise ValueError("Expected FERRO to use the shared Familjen Grotesk font")
    files = {"skin.json": manifest}
    for shader in (folder / "shaders").glob("*.agsl"):
        files[shader.relative_to(folder).as_posix()] = shader
    for name in (font, "fonts/OFL-FamiljenGrotesk.txt"):
        files[name] = root / "misprint" / name

    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as bundle:
        for name, path in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            bundle.writestr(info, path.read_bytes())
    digest = hashlib.sha256(data.getvalue()).hexdigest()[:12]
    out.mkdir(parents=True, exist_ok=True)
    archive = out / f"ferro-{spec['version']}-{digest}.lwp"
    archive.write_bytes(data.getvalue())
    return archive


if __name__ == "__main__":
    print(package(Path(sys.argv[1] if len(sys.argv) > 1 else "dist")))

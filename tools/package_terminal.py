"""Package Terminal UI from this repository, including the shared DM Mono licence."""
import hashlib
import json
import sys
import zipfile
from pathlib import Path


def package(out: Path) -> Path:
    root = Path(__file__).resolve().parent.parent
    skin = root / "terminal-ui"
    manifest = skin / "skin.json"
    spec = json.loads(manifest.read_text(encoding="utf-8"))
    if spec.get("sharedFont") != "dm-mono" or spec["theme"]["font"] != "fonts/DMMono-Medium.ttf":
        raise ValueError("Expected Terminal UI to use the shared DM Mono font")
    files = {"skin.json": manifest}
    for shader in (skin / "shaders").glob("*.agsl"):
        files[shader.relative_to(skin).as_posix()] = shader
    for name in ("fonts/DMMono-Medium.ttf", "fonts/OFL-DMMono.txt"):
        files[name] = root / "misprint" / name

    out.mkdir(parents=True, exist_ok=True)
    archive = out / "terminal-ui.lwp"
    with zipfile.ZipFile(archive, "w") as bundle:
        for name, path in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            bundle.writestr(info, path.read_bytes())
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()[:12]
    return archive.replace(out / f"terminal-ui-{spec['version']}-{digest}.lwp")


if __name__ == "__main__":
    print(package(Path(sys.argv[1] if len(sys.argv) > 1 else "dist")))

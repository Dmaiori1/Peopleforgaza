#!/usr/bin/env python3
"""Validate and stage the current static prototype: python3 scripts/build_static.py"""
from pathlib import Path
import shutil
import sys
from check_site import check

def build(root):
    root = Path(root).resolve()
    pages = ("index.html", "ar.html", "privacy.html", "editorial-policy.html")
    for optional in ("funding-transparency.html", "404.html"):
        if (root / optional).exists() or (root / optional).is_symlink():
            pages += (optional,)
    linked = [name for name in pages if (root / name).is_symlink()]
    if linked: raise ValueError("Public pages must not be symlinks: " + ", ".join(linked))
    missing = [name for name in pages if not (root / name).is_file()]
    if missing: raise ValueError("Missing required pages: " + ", ".join(missing))
    errors = check(root)
    if errors: raise ValueError("\n".join(errors))
    output = root / "dist"
    if output.exists() or output.is_symlink():
        raise ValueError("dist already exists; review and remove the previous output before rebuilding")
    # Copy only reviewed public pages, never repository history, tests or private drafts.
    output.mkdir()
    try:
        for name in pages: shutil.copyfile(root / name, output / name)
        # Preserve the existing custom domain without creating or changing it.
        domain = root / "CNAME"
        if domain.is_symlink(): raise ValueError("Custom domain file must not be a symlink")
        if domain.exists() and not domain.is_file():
            raise ValueError("Custom domain file must be a regular file")
        if domain.is_file(): shutil.copyfile(domain, output / domain.name)
        marker = root / ".nojekyll"
        if marker.is_symlink(): raise ValueError("Static Pages marker must not be a symlink")
        if marker.exists() and not marker.is_file():
            raise ValueError("Static Pages marker must be a regular file")
        if marker.is_file(): shutil.copyfile(marker, output / marker.name)
        artwork = root / "people-for-gaza-artwork.webp"
        if artwork.is_symlink(): raise ValueError("Public artwork must not be a symlink")
        if artwork.is_file(): shutil.copyfile(artwork, output / artwork.name)
        assets = root / "assets"
        if assets.is_symlink(): raise ValueError("Public assets directory must not be a symlink")
        if assets.is_dir():
            (output / "assets").mkdir()
            for name in ("family-scrapbook.webp", "paper-texture.webp"):
                asset = assets / name
                if asset.is_symlink(): raise ValueError("Public assets must not be symlinks")
                if asset.is_file(): shutil.copyfile(asset, output / "assets" / asset.name)
        errors = check(output)
        if errors: raise ValueError("\n".join(errors))
    except (Exception, KeyboardInterrupt):
        # Remove this build's partial output on cancellation, then let it exit.
        shutil.rmtree(output)
        raise
    return output

if __name__ == "__main__":
    try:
        output = build(Path(__file__).resolve().parents[1])
    except (OSError, ValueError) as error:
        print("Build failed:", error, file=sys.stderr)
        sys.exit(1)
    print("Validated static package:", output)
    print("Contains reviewed public pages and assets. No hosting, payments or collection enabled.")

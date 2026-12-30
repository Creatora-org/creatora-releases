"""Generate the download catalog from published GitHub release assets."""
import json
from pathlib import Path
import re
import sys

PRODUCTS = (
    ("Creatora OBS Companion", "companion-v"),
    ("CreatoraWave", "wave-v"),
    ("CreatoraPokeOverlay", "pokeoverlay-v"),
    ("Creatora NeonPath", "neonpath-v"),
)


def version_key(release, prefix):
    tag = release["tag_name"].removeprefix(prefix)
    return tuple(map(int, tag.split(".")))


def downloadable(asset, prefix):
    return asset["state"] == "uploaded" and (
        prefix != "companion-v" or asset["name"].endswith(".zip")
    )


def render(releases):
    lines = ["# Creatora releases", "", "Download the latest stable versions of Creatora desktop tools.", ""]
    for title, prefix in PRODUCTS:
        version_pattern = r"(?:[0-9]{2}\.(?:0[1-9]|1[0-2])\.[1-9][0-9]*|\d+\.\d+\.\d+\.\d+)" if prefix == "pokeoverlay-v" else r"\d+\.\d+\.\d+"
        candidates = [
            release for release in releases
            if release["tag_name"].startswith(prefix)
            and not release["draft"] and not release["prerelease"]
            and re.fullmatch(version_pattern, release["tag_name"][len(prefix):])
            and any(downloadable(asset, prefix) for asset in release["assets"])
        ]
        if prefix == "neonpath-v":
            lines.extend(['<a id="neonpath"></a>', ""])
        lines.extend([f"## {title}", ""])
        if not candidates:
            lines.extend(["No release published yet.", ""])
            continue
        latest = max(candidates, key=lambda release: version_key(release, prefix))
        name = latest["name"]
        if prefix in ("pokeoverlay-v", "neonpath-v"):
            name = f"{title} v{latest['tag_name'][len(prefix):]}"
        lines.extend([f"[{name}]({latest['html_url']})", ""])
        for asset in sorted(latest["assets"], key=lambda asset: asset["name"]):
            if downloadable(asset, prefix):
                lines.append(f"- [{asset['name']}]({asset['browser_download_url']})")
        lines.append("")
    lines.append("[All releases, including test builds](https://github.com/Creatora-org/creatora-releases/releases)")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    releases = [release for page in json.load(sys.stdin) for release in page]
    Path("README.md").write_text(render(releases), encoding="utf-8")

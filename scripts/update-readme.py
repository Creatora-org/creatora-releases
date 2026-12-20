"""Generate the download catalog from published GitHub release assets."""
import json
from pathlib import Path
import re
import sys

PRODUCTS = (
    ("Creatora OBS Companion", "companion-v"),
    ("CreatoraWave", "wave-v"),
    ("CreatoraPokeOverlay", "pokeoverlay-"),
)


def version_key(release, prefix):
    tag = release["tag_name"].removeprefix(prefix)
    if prefix == "pokeoverlay-":
        return release["published_at"]
    return tuple(map(int, tag.split(".")))


def downloadable(asset, prefix):
    return asset["state"] == "uploaded" and (
        prefix != "companion-v" or asset["name"].endswith(".zip")
    )


def render(releases):
    lines = ["# Creatora releases", "", "Download the latest stable versions of Creatora desktop tools.", ""]
    for title, prefix in PRODUCTS:
        candidates = [
            release for release in releases
            if release["tag_name"].startswith(prefix)
            and not release["draft"] and not release["prerelease"]
            and (prefix == "pokeoverlay-" or re.fullmatch(r"\d+\.\d+\.\d+", release["tag_name"][len(prefix):]))
            and any(downloadable(asset, prefix) for asset in release["assets"])
        ]
        lines.extend([f"## {title}", ""])
        if not candidates:
            lines.extend(["No release published yet.", ""])
            continue
        latest = max(candidates, key=lambda release: version_key(release, prefix))
        lines.extend([f"[{latest['name']}]({latest['html_url']})", ""])
        for asset in sorted(latest["assets"], key=lambda asset: asset["name"]):
            if downloadable(asset, prefix):
                lines.append(f"- [{asset['name']}]({asset['browser_download_url']})")
        lines.append("")
    lines.append("[All releases, including test builds](https://github.com/Creatora-org/creatora-releases/releases)")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    releases = [release for page in json.load(sys.stdin) for release in page]
    Path("README.md").write_text(render(releases), encoding="utf-8")

"""Install each catalog entry in a fresh Codex home and check the resolved release."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def check(home, published):
    catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
    env = dict(os.environ, CODEX_HOME=str(home), GIT_TERMINAL_PROMPT="0")

    def codex(*args):
        output = subprocess.check_output(
            ["codex", "plugin", *args, "--json"], cwd=home, env=env, timeout=120
        )
        return json.loads(output)

    market = catalog["name"]
    source = "RexYuan/skills" if published else str(ROOT)
    if codex("marketplace", "add", source)["marketplaceName"] != market:
        raise ValueError(f"Expected marketplace {market}")

    entries = catalog["plugins"]
    names = {entry["name"] for entry in entries}
    if not entries or len(names) != len(entries):
        raise ValueError("Expected a nonempty catalog with unique plugin names")
    available = codex("list", "--marketplace", market, "--available")["available"]
    if {plugin["name"] for plugin in available} != names:
        raise ValueError("Available plugins differ from the local catalog")
    for name in sorted(names):
        selector = f"{name}@{market}"
        result = codex("add", selector)
        path = Path(result["installedPath"]).resolve()
        if home not in path.parents:
            raise ValueError(f"Unexpected install location for {selector}")
        manifest = json.loads((path / "plugin.json").read_text())
        if manifest["name"] != name or manifest["version"] != result["version"]:
            raise ValueError(f"Manifest mismatch for {selector}")

    plugins = codex("list", "--marketplace", market)["installed"]
    installed = {plugin["name"]: plugin for plugin in plugins}
    if set(installed) != names:
        raise ValueError(f"Expected {sorted(names)}, installed {sorted(installed)}")
    for entry in entries:
        plugin = installed[entry["name"]]
        if not plugin["enabled"]:
            raise ValueError(f"{plugin['pluginId']} is disabled")
        for key in ("url", "sha"):
            if plugin["source"][key] != entry["source"][key]:
                raise ValueError(f"Unexpected {key} for {plugin['pluginId']}")
        print(f"PASS {plugin['pluginId']} {plugin['version']} {plugin['source']['sha']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--published", action="store_true", help="install from GitHub")
    with tempfile.TemporaryDirectory() as directory:
        check(Path(directory).resolve(), parser.parse_args().published)

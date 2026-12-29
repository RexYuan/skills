# Rex Yuan’s Codex skills

Install individual plugins from the `rexyuan` marketplace. Each plugin lives in its own repository. The [catalog](.agents/plugins/marketplace.json) pins each release to a specific Git commit.

## Install Technical SVG

Run both commands in your terminal with the Codex CLI. You only need to add the marketplace once.

```sh
codex plugin marketplace add RexYuan/skills
codex plugin add technical-svg@rexyuan
```

[**Technical SVG**](https://github.com/RexYuan/technical-svg) turns code, state tables and sketches into editable diagrams, technical illustrations and icons. It can also review a drawing for missing connections, clipped labels and readability in light and dark themes.

<p align="center">
  <a href="https://github.com/RexYuan/technical-svg/blob/main/GALLERY.md">
    <img src="https://raw.githubusercontent.com/RexYuan/technical-svg/main/skills/technical-svg/references/examples/architecture.svg" width="560" alt="A keypad and Terminal control a shared monitor. Solid arrows show commands and dotted lines show video.">
  </a>
</p>

**[Browse the SVG gallery →](https://github.com/RexYuan/technical-svg/blob/main/GALLERY.md)** · [Usage and requirements](https://github.com/RexYuan/technical-svg#use-it) · [Report an issue](https://github.com/RexYuan/technical-svg/issues)

Try this in a new Codex thread.

> Use $technical-svg to trace a request through this repository. Draw two layouts that show where a cache hit skips work. Preview both at 360 and 640 pixels.

## Browse plugins

Refresh the catalog and list its plugins, including those you haven’t installed.

```sh
codex plugin marketplace upgrade rexyuan
codex plugin list --marketplace rexyuan --available --json
```

To uninstall Technical SVG, run `codex plugin remove technical-svg@rexyuan`.

## Maintain the catalog

Add an entry to [marketplace.json](.agents/plugins/marketplace.json) for each new plugin. Match the name in its `plugin.json`, use the public Git URL and pin the full commit ID of the tested release. To publish an update, bump the plugin version in its own repository and advance the pin here.

Run the installation check from a checkout of this repository with Python 3, Git, the Codex CLI and network access. It installs each plugin in a temporary Codex home and checks its source, version and enabled state.

```sh
python3 scripts/check_install.py              # Before pushing
python3 scripts/check_install.py --published  # After pushing to main
```

[MIT](LICENSE) © 2026 Rex Yuan

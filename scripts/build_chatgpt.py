"""Build private ChatGPT packages from the shared Regain catalog."""
import argparse
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SERVICES = ("brain", "mail")
APP = re.compile(r"(?:asdk_app_|connector_|templated_apps_)[a-zA-Z0-9][a-zA-Z0-9_-]*")


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def package(service, app):
    if service not in SERVICES or not isinstance(app, str) or not APP.fullmatch(app):
        raise ValueError("Expected a supported service and its verified ChatGPT app ID")
    name = "regain-" + service
    src = ROOT / "plugins" / name
    manifest = json.loads((src / "plugin.json").read_bytes())
    ext = manifest["extensions"]["com.openai"]
    if manifest["name"] != name or set(ext) != {"interface", "onboardingSkill"}:
        raise ValueError(f"Review source extensions for {name}")
    if set(manifest) - {"$schema", "name", "version", "description", "author",
                        "homepage", "repository", "license", "extensions"}:
        raise ValueError(f"Review source manifest for {name}")
    ext["apps"] = "./.app.json"
    files = {"plugin.json": encode(manifest),
             ".app.json": encode({"apps": {name: {"id": app, "required": True}}})}
    for path in sorted(src.glob("skills/*/SKILL.md")) + sorted(src.glob("assets/*.png")):
        if not path.resolve().is_relative_to(src.resolve()) or path.is_symlink():
            raise ValueError("Unexpected external package file")
        files[path.relative_to(src).as_posix()] = path.read_bytes()
    ui = ext["interface"]
    for ref in (ext["onboardingSkill"], ui["logo"], ui["composerIcon"]):
        if ref.removeprefix("./") not in files:
            raise ValueError(f"Missing resource for {name}")
    return files


def build(bindings, destination):
    if not bindings or not set(bindings) <= set(SERVICES):
        raise ValueError("Select brain or mail")
    if len(set(bindings.values())) != len(bindings):
        raise ValueError("Each service needs a distinct app")
    packages = {"regain-" + k: package(k, bindings[k]) for k in SERVICES if k in bindings}
    dest = destination.resolve()
    if dest.is_relative_to(ROOT):
        raise ValueError("Keep workspace bindings outside this repository")
    dest.mkdir(parents=True, exist_ok=False)
    entries = []
    for name, files in packages.items():
        local = "./plugins/" + name
        entries.append({"name": name, "source": {"source": "local", "path": local}})
        with ZipFile(dest / (name + ".zip"), "x") as archive:
            for relative, data in files.items():
                target = dest / "catalog" / local / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                archive.writestr(ZipInfo(relative), data, compress_type=ZIP_DEFLATED)
    index = dest / "catalog/.agents/plugins/marketplace.json"
    index.parent.mkdir(parents=True)
    index.write_bytes(encode({"name": "regain-plugins", "plugins": entries}))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destination", type=Path, help="New private directory outside the source")
    for service in SERVICES:
        cli.add_argument("--" + service, metavar="APP_ID")
    args = cli.parse_args()
    try:
        build({k: getattr(args, k) for k in SERVICES if getattr(args, k) is not None},
              args.destination)
    except (ValueError, FileExistsError) as error:
        cli.error(str(error))

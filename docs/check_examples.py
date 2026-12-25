"""Compare the tables and examples of the docs with the source files."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULE = "ovos_tts_plugin_google_tx"
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE",
           "nl-NL", "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]

errors = []


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def compare(what, documented, actual):
    if documented != actual:
        errors.append(f"{what}: documented {documented!r}, source {actual!r}")
    else:
        print(f"ok: {what}")


def section(text, title):
    return text.split(f"\n## {title}\n")[1].split("\n## ")[0]


def rows(text):
    out = []
    for line in text.splitlines():
        if line.startswith("| `"):
            out.append([cell.strip().strip("`") for cell in line.strip("|").split("|")])
    return out


tree = ast.parse(read(f"{MODULE}/__init__.py"))
regional = next(ast.literal_eval(node.value) for node in tree.body
                if isinstance(node, ast.Assign) and node.targets[0].id == "REGIONAL_CONFIGS")
defaults = {}
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and ast.unparse(node.func) == "self.config.get":
        defaults[node.args[0].value] = node.args[1].value

readme = read("README.md")
project = tomllib.loads(read("pyproject.toml"))["project"]
entry_points = project["entry-points"]["opm.tts"]

# `lang` is a key of the TTS base class in ovos-plugin-manager, not of this repo.
table = {row[0]: row[1] for row in rows(section(readme, "Configuration")) if row[0] != "lang"}
compare("config key table", table, {key: json.dumps(value) for key, value in defaults.items()})

conf = json.loads(re.search(r"```json\n(.*?)```", readme, re.S).group(1))["tts"]
compare("module name", [conf["module"]], list(entry_points))
compare("config block", conf[conf["module"]], defaults)

install = re.search(r"uv pip install --prerelease=allow (\S+)", readme).group(1)
compare("package name", install, project["name"])

example = ast.parse(re.search(r"```python\n(.*?)```", readme, re.S).group(1))
names = [alias.name for node in example.body if isinstance(node, ast.ImportFrom)
         for alias in node.names]
classes = {node.name for node in tree.body if isinstance(node, ast.ClassDef)}
compare("example imports", [name for name in names if name not in classes], [])

languages = read("docs/languages.md")
documented = [row for row in rows(section(languages, "Regional tags"))]
expected = [[tag, conf_["lang"], f"translate.google.{conf_.get('tld', 'com')}"]
            for tag, conf_ in regional.items()]
compare("regional table", documented, expected)

common = rows(section(languages, "Common tags"))
compare("leader order", [row[0] for row in common], LEADERS)
for tag, code, host, _listed in common:
    if tag in regional:
        want = [regional[tag]["lang"], f"translate.google.{regional[tag].get('tld', 'com')}"]
    else:
        want = [tag.split("-")[0], "translate.google.<tld>"]
    compare(f"common tag {tag}", [code, host], want)

for page in ("docs/index.md", "docs/languages.md"):
    count = int(re.search(r"(\d+) (?:regional )?tags", read(page)).group(1))
    compare(f"tag count in {page}", count, len(regional))

dockerfile = read("Dockerfile")
docker_page = read("docs/docker.md")
compare("port", set(re.findall(r"9\d{3}", docker_page)),
        set(re.findall(r"^EXPOSE (\d+)", dockerfile, re.M)))
compare("default image language",
        re.search(r"The default is `(\w+)`", docker_page).group(1),
        re.search(r"^ARG GTTS_LANG=(\w+)", dockerfile, re.M).group(1))
interval = re.search(r"interval: (\d+)s", read("docker-compose.yml")).group(1)
compare("healthcheck interval",
        re.search(r"every (\d+) seconds", docker_page).group(1), interval)

print("not compared: the gTTS column of the common tags (gTTS is not in this repo)")
for error in errors:
    print(f"DIFF {error}")
sys.exit(1 if errors else 0)

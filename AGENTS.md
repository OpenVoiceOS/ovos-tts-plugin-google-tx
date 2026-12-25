# ovos-tts-plugin-google-tx

An OpenVoiceOS TTS plugin that synthesizes speech with the speech endpoint of Google Translate, through `gTTS`.
Google does not document the endpoint.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_tts_plugin_google_tx/__init__.py` | `GoogleTranslateTTS` and `REGIONAL_CONFIGS`, the table of tag, code and host |
| `ovos_tts_plugin_google_tx/version.py` | Version numbers |
| `pyproject.toml` | Metadata, dependencies and the `opm.tts` entry point `ovos-tts-plugin-google-tx` |
| `test/end2end/test_tts_intelligibility.py` | Synthesizes phrases, transcribes them and checks the word error rate |
| `Dockerfile`, `docker-compose.yml` | Container that serves the plugin with `ovos-tts-server` |
| `scripts/` | Scripts that change the numbers in `version.py` |
| `docs/` | User pages and `check_examples.py` |

## Setup

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
```

## Test and lint

| Workflow in `.github/workflows/` | Local command |
| :--- | :--- |
| `tts-intelligibility.yml` | `TTS_MAX_WER=0.5 .venv/bin/python -m pytest test/end2end/test_tts_intelligibility.py -v -s` |
| `lint.yml` | `ruff check .` |
| `docker.yml` | `docker build -t google-tx-tts .` |

The intelligibility test needs access to Google Translate and a speech recognition model.

`build-tests.yml` builds and installs the package. It runs no tests.
`opm-check.yml`, `repo-health.yml`, `license_check.yml`, `pip_audit.yml` and `release-preview.yml` call reusable workflows of `OpenVoiceOS/gh-automations`.
`release_workflow.yml` and `publish_stable.yml` publish releases.

Check the docs tables against the code:

```bash
python3 docs/check_examples.py
```

## Rules

- The mean word error rate of the intelligibility test must be `0.5` or less.
- `repo-health.yml` checks the `START_VERSION_BLOCK` and `END_VERSION_BLOCK` markers in `version.py`.
- The release workflows write `version.py`. Do not edit it by hand.
- PR titles use conventional commit prefixes.
- A change to `REGIONAL_CONFIGS` or to a configuration default needs the same change in `README.md` and `docs/`.

## Behavior to know

- `get_tts` receives the session language from `ovos-audio`, so the plugin `lang` key does not apply there.
- A tag in `REGIONAL_CONFIGS` replaces the `tld` setting.
- `voice` is ignored, and the output is MP3.

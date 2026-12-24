# ovos-tts-plugin-google-tx

<!-- agent-hint
covers: what the plugin does, install, configuration keys and a Python example
source: ovos_tts_plugin_google_tx/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) text-to-speech (TTS) plugin speaks with the voices of [Google Translate](https://translate.google.com).
It sends the text through [gTTS](https://github.com/pndurette/gTTS) and writes an MP3 file.

## Disclaimer

gTTS is not affiliated with Google or Google Cloud.
The plugin uses the speech endpoint behind Google Translate, which Google does not document.
It is not [Google Cloud Text-to-Speech](https://cloud.google.com/text-to-speech/).
Its use is a legal gray area.
A change at Google can break the plugin at any time.
Do not use it in production or for commercial purposes.

![The speak button under a translation on the Google Translate web page](gtts.png)

## Install

```bash
uv pip install --prerelease=allow ovos-tts-plugin-google-tx
```

The stable release on PyPI requires an `ovos-plugin-manager` older than 2.0.0, so install a prerelease.

Install the plugin in the Python environment that runs OpenVoiceOS, then restart OpenVoiceOS.
The plugin needs an internet connection. It needs no API key.

## Configuration

Add this to `mycroft.conf`:

```json
{
  "tts": {
    "module": "ovos-tts-plugin-google-tx",
    "ovos-tts-plugin-google-tx": {
      "tld": "com",
      "slow": false,
      "lang_check": false
    }
  }
}
```

| Key | Default | Effect |
| :--- | :--- | :--- |
| `tld` | `"com"` | The host is `translate.google.<tld>`. A [regional tag](docs/languages.md#regional-tags) replaces this value. |
| `slow` | `false` | `true` requests slow speech. |
| `lang_check` | `false` | `true` makes gTTS check the language code before the request. Read the [limits](docs/languages.md#limits) first. |
| `lang` | the `lang` of the `tts` section, or else the top-level `lang` | Applies only to a call that carries no language. See [where the tag comes from](docs/languages.md#where-the-tag-comes-from). |

The plugin has no voice choice: it ignores the `voice` setting.

## Example

```python
from ovos_tts_plugin_google_tx import GoogleTranslateTTS

tts = GoogleTranslateTTS(config={"slow": False})
tts.get_tts("hello world", "hello.mp3", lang="en-GB")
```

The call writes the speech to `hello.mp3` and returns `("hello.mp3", None)`.
The second value holds phonemes, which this plugin does not supply.
The tag `en-GB` selects the host `translate.google.co.uk`.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Languages and accents](docs/languages.md) | The code and Google host that each language tag selects, and the limits |
| [HTTP server and Docker](docs/docker.md) | How to serve the plugin over HTTP from a container |
| [TTS plugins reference, OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/tts-plugins-reference/) | The entry for this plugin among the OVOS TTS plugins |

## Related projects

- [ovos-tts-server](https://github.com/OpenVoiceOS/ovos-tts-server) serves a TTS plugin over HTTP.
- [ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager) loads and configures TTS plugins.

## Credits

[gTTS](https://github.com/pndurette/gTTS) makes the requests to Google Translate.

## License

Apache-2.0. See [LICENSE](LICENSE).

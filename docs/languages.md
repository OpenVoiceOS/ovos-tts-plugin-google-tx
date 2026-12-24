# Languages and accents

<!-- agent-hint
covers: how a language tag selects the gTTS code and the Google host, and the limits
source: ovos_tts_plugin_google_tx/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: ../README.md, docker.md
-->

This page tells you which voice the plugin requests for a language tag.
A voice is the pair of a gTTS language code and a Google host.

## How the plugin selects a voice

The plugin first writes the tag in its standard form, so `en-us` becomes `en-US`.
Then it follows these steps.

```mermaid
flowchart TD
    A[standard language tag] --> B{in the regional table?}
    B -- yes --> C[code and host from the table]
    B -- no --> D{in the gTTS list?}
    D -- yes --> E[whole tag as the code]
    D -- no --> F[part before the first hyphen as the code]
    E --> G[host from the tld setting]
    F --> G
```

## Where the tag comes from

1. The `lang` argument of `get_tts`, when the caller gives one.
2. If not, the `lang` value of the plugin configuration. When OpenVoiceOS loads the plugin, it fills a missing value with the `lang` of the `tts` section, or else with the top-level `lang`.
3. If your own code creates the class without a `lang` value, the language of the OVOS session.

When `ovos-audio` speaks, it passes the session language as the argument.
The `lang` key of the plugin has no effect on that speech.
The session takes its language from the message.
Without one, the session takes the top-level `lang` of `mycroft.conf`.

## Regional tags

These 17 tags have a fixed code and host. The `tld` setting does not apply to them.

| Tag | Code | Host |
| :--- | :--- | :--- |
| `en-AU` | `en` | `translate.google.com.au` |
| `en-GB` | `en` | `translate.google.co.uk` |
| `en-US` | `en` | `translate.google.us` |
| `en-CA` | `en` | `translate.google.ca` |
| `en-IN` | `en` | `translate.google.co.in` |
| `en-IE` | `en` | `translate.google.ie` |
| `en-ZA` | `en` | `translate.google.co.za` |
| `en-NG` | `en` | `translate.google.com.ng` |
| `fr-FR` | `fr` | `translate.google.fr` |
| `fr-CA` | `fr` | `translate.google.ca` |
| `pt-PT` | `pt-PT` | `translate.google.pt` |
| `pt-BR` | `pt` | `translate.google.com.br` |
| `es-ES` | `es` | `translate.google.es` |
| `es-US` | `es` | `translate.google.us` |
| `es-MX` | `es` | `translate.google.com.mx` |
| `zh-CN` | `zh-CN` | `translate.google.com` |
| `zh-TW` | `zh-TW` | `translate.google.com` |

## Common tags

The host `translate.google.<tld>` means that the `tld` setting selects the host.
The last column shows whether gTTS 2.5.4 lists the code.

| Tag | Code | Host | Listed by gTTS |
| :--- | :--- | :--- | :--- |
| `pt-PT` | `pt-PT` | `translate.google.pt` | yes |
| `pt-BR` | `pt` | `translate.google.com.br` | yes |
| `es-CO` | `es` | `translate.google.<tld>` | yes |
| `fr-FR` | `fr` | `translate.google.fr` | yes |
| `it-IT` | `it` | `translate.google.<tld>` | yes |
| `de-DE` | `de` | `translate.google.<tld>` | yes |
| `nl-NL` | `nl` | `translate.google.<tld>` | yes |
| `da-DK` | `da` | `translate.google.<tld>` | yes |
| `kab` | `kab` | `translate.google.<tld>` | no: not supported |
| `hi-IN` | `hi` | `translate.google.<tld>` | yes |
| `bn-IN` | `bn` | `translate.google.<tld>` | yes |
| `mwr` | `mwr` | `translate.google.<tld>` | no: not supported |

gTTS holds the full list of codes. This command prints the list of your installed version:

```bash
gtts-cli --all
```

The `available_languages` property of the plugin returns the same codes.

## Limits

### Hebrew, Javanese, Norwegian Bokmål and Filipino

gTTS lists Hebrew as `iw`, Javanese as `jw`, Norwegian as `no` and Filipino as `tl`.
The plugin sends `he` for `he-IL` and `iw`, `jv` for `jv-ID`, `nb` for `nb-NO` and `fil` for `fil-PH`.
For Filipino, use the tag `tl-PH`. The plugin then sends `tl`.
For Norwegian, use the tag `no-NO`. The plugin then sends `no`.

With `lang_check` set to `true`, gTTS rejects the codes `he`, `jv`, `nb` and `fil`.
With `lang_check` set to `false`, the plugin sends the code to Google without a check.

[Issue #56](https://github.com/OpenVoiceOS/ovos-tts-plugin-google-tx/issues/56) tracks this limit.

### European Portuguese

With `lang_check` set to `true`, gTTS 2.5.4 changes `pt-PT` to `pt`, which it lists as Portuguese (Brazil).
Keep `lang_check` at `false` for European Portuguese.

### Accents and voices

`es-CO` has no regional entry, so it gets no fixed Colombian host.
The plugin does not select a voice by name.

---
[← Prev](index.md) · [Home](index.md) · [Next →](docker.md)

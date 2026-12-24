# HTTP server and Docker

<!-- agent-hint
covers: the container image, its build argument, port and requests
source: Dockerfile, docker-compose.yml, .github/workflows/docker.yml
generated: no
verify: python3 docs/check_examples.py
see: ../README.md, languages.md
-->

The `Dockerfile` builds an image that serves this plugin over HTTP with [ovos-tts-server](https://github.com/OpenVoiceOS/ovos-tts-server).
The server listens on port `9666`.

## Run the published image

```bash
docker run -p 9666:9666 ghcr.io/openvoiceos/ovos-tts-plugin-google-tx:dev
```

The `docker` workflow builds the image on each push to the `dev` branch and pushes it with the tag `dev`.

## Request speech

```bash
curl -o hello.mp3 "http://localhost:9666/v2/synthesize?utterance=hello%20world"
```

The reply is an MP3 file.
Add `&lang=pt-PT` to the address to select the language of one request.
The `GET /status` request returns the plugin name and the languages.
The ovos-tts-server documentation lists its other APIs.

## Build with another language

A request without `lang` gets the language of the image. The default is `en`.
The `GTTS_LANG` build argument sets it:

```bash
docker build --build-arg GTTS_LANG=fr -t google-tx-tts .
docker run -p 9666:9666 google-tx-tts
```

The build installs the plugin from the files of your clone.

## Compose

`docker-compose.yml` names the image tag `latest`.
The `docker` workflow sets that tag for the `master` branch, which does not contain the workflow.
The compose file checks `/status` every 60 seconds.

Before you start the service, do one of these steps:

- To run the published image, change the tag in the `image:` line to `dev`.
- To run a local build, replace the `image:` line with `build: .`.

Then run:

```bash
docker compose up -d
```

## Network

The image needs no API key.
It needs access to the Google Translate host, so it does not work offline.

---
[← Prev](languages.md) · [Home](index.md)

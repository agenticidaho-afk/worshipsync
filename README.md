# WorshipSync
### A free rehearsal desk for church lyric projection

Follow a worship leader through a song, preview the next lines and send approved lyrics to a second screen. This early prototype from [Agentic Idaho](https://agenticidaho.com) is for rehearsals. Please keep a volunteer at the controls. Live singing accuracy has yet to be measured.

**[Download the source ZIP](https://github.com/agenticidaho-afk/worshipsync/archive/refs/heads/main.zip)** · [Test plan](docs/test-plan.md) · [Roadmap](ROADMAP.md)

## Try it in a minute

1. Extract the ZIP and open **WorshipSync.html** in a browser. The desk is one self-contained file. The projector works best on a desktop with an extended display.
2. Select **Run demo** before opening the projector. The sample hymn advances using simulated transcripts. Stop with Escape or **Stop**.
3. Use **Edit lyrics** to paste a set or import plain text. Separate slides with blank lines. The editor can export the text to a file. Only use lyrics you may display.
4. Select **Open projector** and allow a pop-up. Move it to the second display and double-click for full screen. Arrow keys work in the operator window. Blackout keeps the screen blank until Restore.
5. Enter “I once was lost” in the phrase field. Observe identifies a slide, Assist offers a confirmation button, and Automatic follows exact adjacent matches. Moving manually cancels listening. Restart the microphone and select a mode to resume.

## Listen locally

**Browser** — Start local mic requests on-device English recognition only. Support varies. If offered, installing a speech pack requires an initial download. When unavailable, use manual controls or desktop Whisper. The site and file versions do not include model weights.

**Desktop** — Optional experimental Python helper. Use a clean virtual environment with Python 3.11 or 3.12. Install [faster-whisper](https://github.com/SYSTRAN/faster-whisper) and NumPy. Obtain a compatible model directory such as [tiny.en](https://huggingface.co/Systran/faster-whisper-tiny.en) from a trusted source. Verify files and review dependency and model terms before use. From the extracted folder run the following with your local model path.

```sh
python -m pip install faster-whisper numpy
python desktop.py "/path/to/local-model-directory"
```

Keep the terminal open. In the newly opened local tab choose **Start Whisper**. Grant microphone access and stay in Observe for the first run. Audio goes to the loopback helper on the same computer. Keep the session URL private. Stop the mic and press Ctrl+C in the terminal when finished. Setup needs internet unless dependencies and the model are already local.

## Limits and verification

- The matching score is word overlap at aligned positions. It does not estimate microphone quality or model confidence. Three distinct words are required. Repeated identical slides, short refrains or uncertain matches can leave the screen unchanged.
- An ending phrase highlights the next cue. Automatic waits for matching words on the adjacent slide and can lag the singer. Distant or approximate matches require confirmation. No calibrated beat prediction yet.
- Browser checks use simulated input. Hardware, actual local language packs, Whisper weights, LFM models, phone pairing, FreeShow and ProPresenter integration remain unvalidated. This version provides its own output window.
- Run `node check.cjs` and `python test_transport.py`. With Playwright and Chrome installed run `python test_desk.py`. See [automated checks](https://github.com/agenticidaho-afk/worshipsync/actions).

[Architecture](docs/architecture.md) · [Security](SECURITY.md) · [Privacy](PRIVACY.md) · [Contributing](CONTRIBUTING.md) · [Apache 2.0](LICENSE)

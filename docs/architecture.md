# Architecture proposal

Audio input -> streaming recognition or phonetic alignment -> known-lyric tracker -> transition predictor -> deterministic command validator -> presentation adapter.

The model never generates public-facing lyrics or commands arbitrary software. The operator imports an authorized set list and approved slide mapping. Identical chorus text may be ambiguous; preserve state and hold when an unexpected branch cannot be resolved. A separate human override must remain available even if the agent crashes.

Start with a simulated presentation adapter. Prefer documented local APIs and authenticated connections. Where the target presentation API has weak authentication, isolate it on a trusted local network; do not expose it to the internet. Pairing to the agent does not secure the underlying presentation API by itself.

Benchmark lightweight recognition and known-lyric matching first. Evaluate LFM3 Audio if a suitable runtime and model license are verified; a small text model is optional and outside the timing-critical loop. Design modular interfaces so the engine can run on a phone or desktop without depending on any private Agentic Idaho service.

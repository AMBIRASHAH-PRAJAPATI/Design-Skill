# Media and creative work (optional)

Ordinary UI tasks must not depend on rendering video or AI media generation.

| Need | Tool | Note |
|---|---|---|
| Play media | `<video>`, `<audio>`, captions, controls | no sound autoplay; poster; reduced data |
| In-browser capture or processing | Canvas, Web Audio, MediaRecorder, WebCodecs | check support; use workers |
| Server or CLI video edits | FFmpeg (ffmpeg-skill) | codec licensing; heavy |
| Video from code | Remotion (own licence, paid for some companies) or HyperFrames (Apache 2.0) | render time |
| Scroll-scrubbed flythrough | scroll-world | needs paid AI generation services; confirm budget first; static fallback |
| Product UI demo | Stageshow approach | label as illustration |
| GIF | gifenc (old release) or FFmpeg | prefer video formats |
| Live code | Sandpack | weight; lazy-load |
| Lottie | dotLottie web player | pause off-screen; still frame |

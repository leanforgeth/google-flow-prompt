# Thai Dialogue, 3-Stem Audio & On-Screen Text

Provenance markers: `[V]` verified from official docs · `[E]` observed in real Flow tests · `[U]` linguistics literature / working heuristic pending broader testing.

## 1. 3-Stem Audio & Cross-Shot Voice Tag Lock `[E]`

Separate all three audio stems cleanly inside `Audio:` (or JSON `"audio"`):
1. **Dialogue:** Repeat the exact same voice descriptor before `says:` on every shot—e.g., `Calm warm 32-year-old Thai man voice says: "..."`—even when camera angles change.
2. **SFX:** 1–2 tactile sounds grounded in visible motion—e.g., `SFX: crisp wooden tap, gentle pour into ceramic cup.`
3. **Ambient:** Subtle natural environmental bed—e.g., `Ambient: soft rain on glass, distant cafe murmur.` For intentionally silent shots on `Omni Flash 1.2`, `"No dialogue"` is supported `[V]`; on `Veo 3.1 Lite`, avoid `silence`/`quiet`/`room tone` inside speaking shots `[E]`.

Note: `@Voice` voice-asset binding is supported exclusively under `Omni Flash 1.2 + Ingredients` (see [Flow Models and Modes](flow-models-and-modes.md)).

## 2. Thai Spoken Dialogue Hygiene Rules `[E]`

Flow TTS frequently misreads abbreviations, repeat signs, or numerals. Apply these rules to every Thai utterance after `says:`:
- **No Thai repetition mark (`ๆ`):** Spell repeated words in full (`เบาๆ` -> `เบาเบา`, `ค่อยๆ` -> `ค่อยค่อย`, `จริงๆ` -> `จริงจริง`).
- **No Arabic or Thai digits (`0–9`, `๐–๙`):** Spell every number as Thai words (`21` -> `ยี่สิบเอ็ด`, `40` -> `สี่สิบ`, `3` -> `สาม`).
- **Tens-unit `1` must use `เอ็ด`:** Write `21` as `ยี่สิบเอ็ด` (never `ยี่สิบหนึ่ง` or `ยี่สิบเดียว`) and `81` as `แปดสิบเอ็ด` (never `แปดสิบเดียว`). Common noun compounds such as `คนเดียว`, `ร้อยเดียว`, and `พันเดียว` remain valid.
- **Breathing spaces only:** Use 1–2 natural pause spaces per short sentence; omit parentheses and slashes inside spoken quotes.

## 3. Calibrated Thai Syllable & Character Budgets by Duration `[E]/[U]`

Linguistic note: Natural human Thai speech averages `4.5–4.7` syllables/sec (Coupé et al., 2019) `[U]`. Accounting for Flow TTS lead-in and tail buffers (`~1.5s`), clean lip-sync without clipped endings holds around `3.2–4.0` syllables/sec `[E]/[U]`:

| Shot Duration | Pace | Recommended Ceiling (Syllables) | Thai Characters (Excl. Spaces) |
|---|---|---|---|
| `4s` | Normal | `<= 10` | `<= 28` |
| `6s` | Normal | `<= 16` | `<= 44` |
| `8s` | Slow / emotional | `<= 14` | `<= 40` |
| `8s` | Normal (recommended) | `<= 22` | `<= 60` |
| `8s` | Brisk / review | `<= 24` | `<= 70` |
| `10s` | Normal | `<= 28` | `<= 76` |
| `10s` | Brisk | `<= 30` | `<= 85` |

When dialogue exceeds the shot ceiling, split across two shots (`Frames` or `Extend <= 10s`) rather than cramming speech into one clip.

## 4. On-Screen Signage & Anti-Subtitle Guards `[E]`

- **Short English signs (`1–3` words):** Specify exact wording in single quotes with physical material and placement—e.g., `warm neon sign reading 'DESIGN LAB' mounted on the concrete wall`.
- **Thai on-screen text:** Video models frequently garble Thai script on signs; avoid prompting Thai lettering in-scene and composite Thai titles in post-production.
- **Anti-subtitle guard:** Include model-appropriate negative guards on every speaking shot (`No subtitles, no captions, no on-screen text, no watermark.` on Omni; `Avoid: subtitles, captions, on-screen text, watermark, logo` on Veo).

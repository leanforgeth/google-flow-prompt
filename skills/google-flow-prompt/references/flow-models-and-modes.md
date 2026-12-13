# Google Flow Models and Workflow Modes

Provenance markers: `[V]` verified from official Google documentation (`support.google.com/flow`, Vertex AI, Gemini API) · `[E]` observed in real Flow tests · `[U]` working heuristic pending broader testing.

## 1. Google Flow Model Matrix (December 2026)

| Model | Type | Duration / Aspect Ratio `[V]` | Credits & Key Notes `[V]` |
|---|---|---|---|
| **Veo 3.1 Lite** | Primary video (default — lower credit cost) | `Text-to-Video` / `Frames`: `4s`, `6s`, `8s` · `Ingredients`: **`8s` only** (`16:9` / `9:16`) | Lower credit cost than Omni; best default for short clips and multi-shot character workflows. Keep prompts `<= 720` heuristic tokens (`1,024` hard cap); no `@Voice` or `Extend`. |
| **Omni Flash 1.2** (`gemini-omni-1.2-flash`) | Advanced video (voice lock / long extension) | `3–15s` flexible (`3–10s` on free tier), `16:9` / `9:16` | Supports `Text-to-Video`, `Frames`, `Ingredients`, `Extend` (`<= 10s`, Plus/Pro/Ultra), `V2V`, and `@Voice`; `131,072`-token context window. |
| **Nano Banana 2** | Still image (default) | Still `16:9` / `9:16` / `1:1` | Generates character reference portraits (`Ingredients`) and optional Start Frames (`Frames`). |
| **Nano Banana Pro** | Still image (sunsetting) | — | **Scheduled sunset `2026-12-22` `[V]`.** Never recommend as default. |

## 2. Modes and Feature Eligibility `[V]`

| Mode / Feature | Supported Models | Requirements & Constraints |
|---|---|---|
| **Ingredients** (skill default) | Veo 3.1 Lite (`8s` only), Omni Flash 1.2 (`3–15s`) | Attach character or object reference images and shoot direct video without generating a Start Frame per shot. Lock a full 4-layer `Scene & Light` and `cm` `Physical Scale Lock` in every shot. |
| **Frames** (Start / End Frame) | Veo 3.1 Lite (`4s`/`6s`/`8s`), Omni Flash 1.2 (`3–15s`) | Feed a `Nano Banana 2` still or the previous clip's last frame as Start Frame. Write prompts Motion-First; best for strict room layout and object-scale lock. |
| **Text-to-Video** | Veo 3.1 Lite (`4s`/`6s`/`8s`), Omni Flash 1.2 (`3–15s`) | Best for quick standalone shots or scenes without a recurring cast. |
| **`@Voice`** | **Omni Flash 1.2 + Ingredients only** | Locks a character's voice via a voice asset. **Unsupported on Veo 3.1 Lite and unsupported in `Frames`, `Text-to-Video`, `Extend`, or `V2V`.** |
| **Extend** | **Omni Flash 1.2** (Plus/Pro/Ultra) | Extends a clip up to **`10s` per step**. **The timeline always resets to `0s` in the extension prompt** (never write `00:08-00:16`). |
| **V2V (Video-to-Video)** | **Omni Flash 1.2** | Restyles camera, look, or detail from a source clip while preserving motion structure. |

## 3. Non-Existent Google Flow Web UI Names `[V]`

Never emit these deprecated or phantom UI names in prompts or instructions (not present in the Dec 2026 Flow web UI):
- `Veo 3.1 Fast` (Flow web UI exposes `Veo 3.1 Lite` or `Omni Flash 1.2`)
- `Jump to` (legacy scene-switch control is absent from standard Flow modes)
- `Enhance Prompt` (no auto-expand prompt toggle exists in the Flow UI)
- `Frame-to-Video` as a literal UI mode label (Flow web UI labels this mode `Frames`)

## 4. Multi-Shot Workflows, Compact Intake & Bottom Tips

### 4.1 Default: 2-Turn Character `Ingredients` -> Direct Shots (No Start Frames) `[V]/[U]`

1. **Turn 1 (Story + Cast):** Outline the story beats, recommend the minimal cast (`1–2` characters), and emit **Nano Banana 2** character reference prompt(s) in the exact video aspect ratio (`9:16` or `16:9`) and realism tier (`Amateur` / `มือสมัครเล่น`, `Decent` / `พอใช้ได้`, `Good` / `ดี`, `Pro` / `มืออาชีพ`) so the user can generate and pick character assets first.
2. **Turn 2 (Direct Video Shots):** Once the user confirms the character image(s), emit **`Ingredients`** shot prompts (default **`Veo 3.1 Lite · Ingredients · 8s`**, or **`Omni Flash 1.2 · Ingredients`** when `@Voice` or `3–15s` duration is needed) locked to the same realism tier and naming which character `Ingredient` to attach per shot.
3. Remind the user before generating audio video clips: **Settings -> disable `Return silent videos`** (Thai replies: `ก่อนกดสร้างบน Flow: ตรวจ Settings -> ปิด Return silent videos`).

### 4.2 Alternative for Strict Scene & Scale Continuity: Start-Frame `Frames` `[E]`

1. Use `Frames` when strict room geometry, lighting direction, tiny-prop proportions, frame-to-frame motion continuity, or `4s`/`6s` clips on **Veo 3.1 Lite** are required.
2. Generate Shot 1's Start Frame with **Nano Banana 2** in the video's aspect ratio and realism tier, then prompt the video shot in **`Frames`** using Motion-First phrasing.
3. Chain subsequent shots from the previous clip's last frame in **`Frames`**, or use **`Extend`** (`Omni Flash 1.2`, `<= 10s`, timeline starting at `0s`).

### 4.3 Compact 1-Round Intake (`<= 600` Chars) & Bottom `Tip:` Templates

- **Intake rules:** Ask at most one round with `<= 3` numbered items, zero code fences, zero raw prompt labels (`Subject & Action:`), and `<= 600` chars total. Match the user's language (English `"use defaults"` or Thai `"ตามค่าเริ่มต้น"` with headers like `**ตัวละคร 1 · ...**` and `**ช็อต 1 · ...**`):
  > Quick 3-point setup before writing prompts (reply "use defaults" to proceed):
  > 1. Story/product, shots, dialogue & realism tier: Amateur / Decent (Affiliate/UGC default) / Good (general default) / Pro (film/ad)
  > 2. Aspect ratio & model (default: `9:16` · `Veo 3.1 Lite` `8s`; `Omni Flash 1.2` for `@Voice` or `>8s`)
  > 3. Mode & assets: (a) 2-turn Character `Ingredients` (default), or (b) `Frames` / `Text-to-Video`? Tell me if you already have character/product photos or want a Flow UI setup guide.
- **Mandatory bottom `Tip:` (placed outside code fences after the last block):**
  - From `Veo 3.1 Lite · Ingredients`: `Tip: Need tighter room/scale lock or 4s/6s clips? Switch to Start-Frame (Frames). Need @Voice, Extend, or 3–15s clips? Switch to Omni Flash 1.2. You can also shift realism tier (Amateur / Decent / Good / Pro) anytime.`
  - From `Frames` or `Text-to-Video`: `Tip: Want to skip generating Start Frames per shot and switch camera angles freely? Try 2-turn Character Ingredients, or ask to shift realism tier (Amateur / Decent / Good / Pro).`

### 4.4 First-Time Google Flow Web UI Setup Checklist `[V]/[E]`

When the user asks how to set up Google Flow or requests a first-time walkthrough, place this 4-step checklist outside code fences before the prompt blocks (match the user's language):
1. **Create project & set aspect ratio:** Open `labs.google/fx/tools/flow`, start a project, and select `9:16` (TikTok/Shopee/Reels/Shorts) or `16:9` (YouTube/short films).
2. **Enable audio & choose model:** Open **Settings**, turn **OFF `Return silent videos`**, and pick **Veo 3.1 Lite** (default — lower credits; `8s` in `Ingredients`, `4s`/`6s`/`8s` in `Frames`/`Text-to-Video`) or **Omni Flash 1.2** (`@Voice`, `Extend`, `V2V`, `3–15s`).
3. **Prepare reference still (`Nano Banana 2` or existing photo):** Generate Turn 1 character/product portrait(s) in the same aspect ratio and realism tier as the video—or upload your own existing photo to skip Turn 1.
4. **Attach asset & run shots:** Switch to **`Ingredients`** (default) or **`Frames`**, attach the reference image named in each shot header, and paste Shot 1 / Shot 2 one block at a time.

# Changelog

## 1.2.2 — 2026-12-13
- Upgraded the 1-round setup intake and workflow guidance across `SKILL.md`, `references/flow-models-and-modes.md`, and `agents/openai.yaml` to check whether character/product photos already exist (auto-skipping Turn 1 still generation) and offer a 4-step first-time Google Flow Web UI setup checklist.
- Added complete bilingual **Quick Setup & Usage Guide** sections (Google Flow Web UI setup, guided vs one-shot skill invocation examples, 2-turn paste workflow, and 4-tier realism comparison table) to `README.md` and `README.th.md`.
- Extended `CLARIFICATION_CUE_RE` in `check_flow_prompt.py`, added fixtures `C45`–`C46` (`46` total fixtures), and bumped synchronized package and plugin manifests to `1.2.2`.

## 1.2.1 — 2026-12-13
- Translated all four skill reference files (`references/flow-models-and-modes.md`, `references/genres-camera-and-json.md`, `references/dialogue-and-audio.md`, `references/policy-and-troubleshooting.md`) into concise English to cut context-token overhead and unify global skill readability while preserving all `[V]`/`[E]`/`[U]` provenance tags, Thai spoken-dialogue rules (`ๆ`, digits, `เอ็ด`), Thai policy/lure/coercion trigger terms, bilingual tier/header aliases, and `README.th.md`.
- Added fixture `C44` for the English 4-tier 1-round intake prompt, updated the `MISSING_SILENT_REMINDER` warning message in `check_flow_prompt.py`, and bumped synchronized package and plugin manifests to `1.2.1`.

## 1.2.0 — 2026-12-13
- Added selectable 4-tier **Production Grade & Realism Tiers** (`Amateur` / `มือสมัครเล่น`, `Decent` / `พอใช้ได้`, `Good` / `ดี`, `Pro` / `มืออาชีพ`) across `SKILL.md`, `references/genres-camera-and-json.md`, `references/flow-models-and-modes.md`, `agents/openai.yaml`, and READMEs, with context-aware defaults (`Decent` for Affiliate/UGC clips, `Good` for general clips, `Pro` for short films/commercials).
- Added anti-AI realism and still-to-video continuity rules requiring matching smartphone lenses (`24mm–28mm` deep focus), real room/window light, and unretouched skin/fabric texture across `Nano Banana 2` stills and video shots in `Amateur`/`Decent` tiers without destructive quality-degrading wording.
- Enhanced `skills/google-flow-prompt/scripts/check_flow_prompt.py` with `--tier {auto,amateur,decent,good,pro}`, middle-dot header tier parsing, and three advisory warnings (`REALISM_DESTRUCTIVE_QUALITY_CUE`, `REALISM_TIER_POLISH_CONFLICT`, `REALISM_STILL_VIDEO_MISMATCH`), plus fixtures `C39`–`C43` and unit tests.
- Bumped synchronized package and plugin manifests to `1.2.0`.

## 1.1.1 — 2026-12-12
- Added the `POLICY_COERCION_CUE` advisory WARN to `skills/google-flow-prompt/scripts/check_flow_prompt.py`. It flags money-for-silence, threat, and theft or evidence-destruction cues in Thai and English inside every Flow prompt block (synopsis and caption blocks are skipped) after a crime-drama episode that stacked them was refused on every shot.
- Added a **Conflict without coercion** writing rule to `SKILL.md` Step 3 and a crime-drama row plus a "might violate our policies" fix to `references/policy-and-troubleshooting.md`.
- Added fixtures `C37`–`C38`. Bumped the synchronized manifests to `1.1.1`.

## 1.1.0 — 2026-12-12
- Switched the default video model to **Veo 3.1 Lite** (lower credit/effort cost) across `SKILL.md`, `references/flow-models-and-modes.md`, `agents/openai.yaml`, and READMEs, with **Omni Flash 1.2** recommended when `@Voice`, `Extend`, `V2V`, or `3–15s` clips are needed.
- Upgraded `Step 1` to a compact 1-round Hybrid Intake Grill (`<= 3` items, `<= 600` chars, zero code fences, auto-skipped when brief details are complete) offering **2-Turn Character `Ingredients` -> Direct Shots (Default, no Start Frames)**, **Start-Frame `Frames`**, and **Standalone `Text-to-Video`**.
- Separated mode-specific visual rules (`Ingredients` omits repeated face/outfit descriptions while locking 4-layer `Scene & Light` + `cm` `Physical Scale Lock` every shot; `Frames` stays Motion-First) and added mandatory bottom alternative-mode `Tip:` reminders on every prompt output.
- Updated `skills/google-flow-prompt/scripts/check_flow_prompt.py` to enforce Veo `Ingredients` `8s`-only duration (`SPEC_VEO_INGREDIENTS_DURATION`), require explicit `Ingredients` mode on Markdown `@Voice` blocks, recognize `ตามค่าเริ่มต้น`/`use defaults` intake cues, and added fixtures `C33`–`C36`.

## 1.0.1 — 2026-12-12
- Translated `skills/google-flow-prompt/SKILL.md` and `skills/google-flow-prompt/agents/openai.yaml` into English for global readability on `skills.sh` while preserving all Google Flow model/mode rules, safety gates, and Thai spoken dialogue rules (`ๆ`, digits, `เอ็ด`).
- Included the English root `README.md` with Thai documentation preserved at `README.th.md` (merged in PR #2).
- Bumped synchronized package and plugin manifests (`SKILL.md`, `package.json`, `.claude-plugin/*`, `.cursor-plugin/*`) to `1.0.1`.

## 1.0.0 — 2026-12-11
- Initial release of `google-flow-prompt` Agent Skill (Omni Flash 1.2, Veo 3.1 Lite, Nano Banana 2) built from Lean Research Council `RES-014` and `RES-015`.
- Added modular 4-file `references/` layout (`flow-models-and-modes.md`, `genres-camera-and-json.md`, `dialogue-and-audio.md`, `policy-and-troubleshooting.md`) with explicit `[V]`/`[E]`/`[U]` provenance markers.
- Added zero-dependency Python 3.9+ validator `skills/google-flow-prompt/scripts/check_flow_prompt.py` (Exit `0`/`1`/`2`, `--strict`, `--json`, `--raw`, Thai-safe compound masking, zero-width policy defense, disjoint BPE token estimator, and calibrated Thai speech budgets).
- Added dual `npx` installation support (`npx skills add leanforgeth/google-flow-prompt` and `npx github:leanforgeth/google-flow-prompt`), multi-host manifests (Claude Code, Cursor, Codex, Antigravity, Gemini CLI, OpenCode), and deterministic Gemini Skills `.zip` exporter.

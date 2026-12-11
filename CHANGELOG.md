# Changelog

## 1.0.1 — 2026-12-12
- Translated `skills/google-flow-prompt/SKILL.md` and `skills/google-flow-prompt/agents/openai.yaml` into English for global readability on `skills.sh` while preserving all Google Flow model/mode rules, safety gates, and Thai spoken dialogue rules (`ๆ`, digits, `เอ็ด`).
- Included the English root `README.md` with Thai documentation preserved at `README.th.md` (merged in PR #2).
- Bumped synchronized package and plugin manifests (`SKILL.md`, `package.json`, `.claude-plugin/*`, `.cursor-plugin/*`) to `1.0.1`.

## 1.0.0 — 2026-12-11
- Initial release of `google-flow-prompt` Agent Skill (Omni Flash 1.2, Veo 3.1 Lite, Nano Banana 2) built from Lean Research Council `RES-014` and `RES-015`.
- Added modular 4-file `references/` layout (`flow-models-and-modes.md`, `genres-camera-and-json.md`, `dialogue-and-audio.md`, `policy-and-troubleshooting.md`) with explicit `[V]`/`[E]`/`[U]` provenance markers.
- Added zero-dependency Python 3.9+ validator `skills/google-flow-prompt/scripts/check_flow_prompt.py` (Exit `0`/`1`/`2`, `--strict`, `--json`, `--raw`, Thai-safe compound masking, zero-width policy defense, disjoint BPE token estimator, and calibrated Thai speech budgets).
- Added dual `npx` installation support (`npx skills add leanforgeth/google-flow-prompt` and `npx github:leanforgeth/google-flow-prompt`), multi-host manifests (Claude Code, Cursor, Codex, Antigravity, Gemini CLI, OpenCode), and deterministic Gemini Skills `.zip` exporter.

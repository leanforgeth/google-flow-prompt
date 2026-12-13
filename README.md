# google-flow-prompt

**Language:** English | [ภาษาไทย](README.th.md)

Shared Agent Skill for writing copy-ready **Google Flow** prompts (**Veo 3.1 Lite** default for lower credit cost, **Omni Flash 1.2**, and **Nano Banana 2**), featuring selectable 4-tier **Production Grade & Realism Controls** (`Amateur` / `Decent` / `Good` / `Pro` to avoid overly slick AI visuals in Affiliate and UGC clips), a compact 1-round intake grill, a 2-turn Character `Ingredients` -> Direct Shots default workflow (with Start-Frame `Frames` and `Text-to-Video` alternatives plus bottom mode tips), 4-layer scene construction, 3-stem audio, clean Thai spoken dialogue, and Google safety policy gates.

Researched and verified through Lean Research Council (`RES-014` and `RES-015`) with a zero-dependency package structure (Python 3.9+ stdlib and Node >= 18 built-ins).

## Install via `npx`

Two direct installation methods are supported from GitHub:

### 1. Via `npx skills` (Recommended — Multi-Agent)

```bash
# Install globally for Codex, Claude Code, and Antigravity
npx skills add leanforgeth/google-flow-prompt -g -a codex claude-code antigravity -y

# Or install for the current project only
npx skills add leanforgeth/google-flow-prompt -a codex claude-code -y
```

### 2. Via the Package CLI Installer (`npx github:...`)

```bash
# Install into the current project (default: agents and claude-code)
npx github:leanforgeth/google-flow-prompt

# Install globally across multiple agents
npx github:leanforgeth/google-flow-prompt --global --agent codex claude-code antigravity cursor

# List packaged files or preview actions without modifying files
npx github:leanforgeth/google-flow-prompt --list
npx github:leanforgeth/google-flow-prompt --global --dry-run
```

Note for global Codex installs: if `CODEX_HOME` is unset, the installer places the skill at `~/.agents/skills/google-flow-prompt` to match the `skills` CLI; if `CODEX_HOME` is set, it installs to `$CODEX_HOME/skills/google-flow-prompt`.

## Quick Setup & Usage Guide

### 1. One-Time Google Flow Web UI Setup

1. Open Google Flow (`https://labs.google/fx/tools/flow`), create a project, and choose your aspect ratio (`9:16` vertical for TikTok, Shopee Video, Reels, or Shorts; `16:9` horizontal for YouTube or short films).
2. Open **Settings** and **turn off `Return silent videos`** so spoken Thai dialogue, SFX, and ambience render with sound.
3. Pick the video model matching your clip:
   - **Veo 3.1 Lite** (default — lower credit cost): `8s` in `Ingredients`; `4s`, `6s`, or `8s` in `Frames` and `Text-to-Video`.
   - **Omni Flash 1.2**: choose when you need `@Voice` (`Ingredients` only), `Extend` (`<= 10s`), `V2V`, or flexible `3–15s` durations.

### 2. Invoke the Skill in Your AI Agent

Call `/google-flow-prompt` (Claude Code, Antigravity, Gemini CLI) or `$google-flow-prompt` (Codex) in two ways:

- **Guided 1-Round Setup (short brief):** Send a brief idea without specifying settings. The skill asks **one compact 3-item check** covering (1) story/dialogue and realism tier, (2) aspect ratio and Flow model, and (3) workflow mode, existing character/product photos, or a first-time Flow UI setup walkthrough. Reply `"use defaults"` (or `"ตามค่าเริ่มต้น"`) to start immediately, or customize any item.
- **One-Shot Brief (skips intake):** Include your tier, aspect ratio, model, and whether you already have character/product photos to receive copy-ready prompts on the first reply.

```text
# Example 1: Affiliate review using an existing product photo (skips Turn 1)
/google-flow-prompt 2-shot 9:16 TikTok Affiliate review for a beige 14 cm insulated tumbler, Amateur realism tier, Veo 3.1 Lite Ingredients 8s, I already have the product photo, Thai dialogue.

# Example 2: 2-turn short drama from scratch (Turn 1 cast still -> Turn 2 video shots)
/google-flow-prompt 3-shot 16:9 rainy-night coffee shop drama in Pro tier, Veo 3.1 Lite 2-turn Ingredients, include Flow UI setup steps.

# Example 3: Locked voice across shots on Omni Flash 1.2
$google-flow-prompt 2-shot 9:16 skincare routine in Good tier, Omni Flash 1.2 Ingredients with @Voice, 10s per shot.
```

### 3. Paste Into Google Flow (2-Turn Default Workflow)

1. **Turn 1 — Generate or Upload Reference Stills (`Nano Banana 2`):** Paste the Turn 1 `Nano Banana 2 · Still` prompt into Flow's image tool in the same aspect ratio and realism tier as your video, then save your chosen character image. Skip Turn 1 if you already have your own character or product photo.
2. **Turn 2 — Generate Direct Video Shots (`Ingredients` default):** Switch Flow to **`Ingredients`**, attach the character or product image named in each block header (`Attach: Character 1`), paste Shot 1 / Shot 2 (Labeled Structured Prose by default, or opt-in Compact Format-A JSON), and generate. If room layout or tiny prop scale drifts across shots—or if you want `4s`/`6s` Veo clips—ask the skill to switch to Start-Frame **`Frames`** mode.

### 4. Production Grade & Realism Tiers

Choose a realism tier to match genuine human filming craft rather than overly polished AI visuals:

| Tier (EN / TH) | Best For & Default | Camera & Lens | Lighting, Skin & Audio |
|---|---|---|---|
| **Amateur** (`มือสมัครเล่น`) | Raw Affiliate / UGC reviews, candid customer or stall demos | `24mm–26mm` smartphone deep focus, slight off-center handheld micro-sway | Available indoor LED or window light, unretouched pores and creases, close smartphone mic with real room ambience |
| **Decent** (`พอใช้ได้`) | **Default for Affiliate / UGC briefs**; everyday seller on a desk stand | `26mm–28mm` smartphone on a tabletop stand, steady straightforward framing | Window daylight or simple room fill, neat everyday surfaces (`Clean Everyday Realism`), clear indoor smartphone speech |
| **Good** (`ดี`) | **Default for general clips**; creator reviews, vlogs, tutorials | `28mm–35mm` lens, 4-layer depth, smooth controlled push-in or drift | Shaped directional daylight or soft fill, natural skin pores preserved, crisp close-mic voice |
| **Pro** (`มืออาชีพ`) | **Default for short films, drama, and brand commercials** | `35mm–50mm` prime lens, `shallow depth of field`, tripod, dolly, or gimbal | Motivated key + rim/fill light, art-directed 4-layer set, polished 3-stem sound design |

## Multi-Platform Support

- **Claude Code / Cursor:** Plugin manifests at `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `.cursor-plugin/plugin.json`.
- **Codex:** Agent configuration in `skills/google-flow-prompt/agents/openai.yaml`.
- **Gemini Skills (`.zip`):** Export a clean, deterministic `.zip` archive with:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/export_gemini_skill.py
```

The output archive is written to `dist/google-flow-prompt-gemini-skill.zip` (containing only `SKILL.md` and `references/*.md`, with no scripts or temporary files).

## Automated Prompt Linter (`check_flow_prompt.py`)

Validate both multi-shot skill documents and raw single prompts (`--raw`) using Python 3.9+ stdlib only:

```bash
# Validate skill output (Exit 0 = PASS, 1 = WARN, 2 = HARD_BLOCK)
python3 skills/google-flow-prompt/scripts/check_flow_prompt.py output.md

# Strict mode (promotes WARN to Exit 2) with JSON output
python3 skills/google-flow-prompt/scripts/check_flow_prompt.py output.md --strict --json

# Lint a single bare prompt directly for Veo 3.1 Lite (optional --tier amateur|decent|good|pro)
python3 skills/google-flow-prompt/scripts/check_flow_prompt.py prompt.txt --raw --model veo31-lite --tier amateur
```

## Repository Structure

```text
.
├── bin/google-flow-prompt.mjs                 # npx CLI installer (Node >= 18 built-ins)
├── skills/google-flow-prompt/
│   ├── SKILL.md                               # Core skill instructions (< 12,000 bytes)
│   ├── LICENSE                                # MIT License
│   ├── agents/openai.yaml                     # Codex metadata and default prompt
│   ├── references/
│   │   ├── flow-models-and-modes.md           # Models, modes, @Voice eligibility, and Extend
│   │   ├── genres-camera-and-json.md          # 4 realism tiers, 4-layer scenes, camera moves, and Compact JSON
│   │   ├── dialogue-and-audio.md              # 3-stem audio, Thai dialogue, syllable budgets, and signage
│   │   └── policy-and-troubleshooting.md      # Google policy gates, sanitization, and silent-clip fixes
│   └── scripts/check_flow_prompt.py           # Zero-dependency Python stdlib prompt linter
├── scripts/
│   ├── validate_package.py                    # Package, skill, and manifest validator
│   └── export_gemini_skill.py                 # Deterministic Gemini Skills .zip exporter
└── tests/
    ├── fixtures/cases.json                    # Linter test fixtures (pass, warn, and hard-block cases)
    ├── test_google_flow_prompt.py             # Unit tests
    └── install_smoke.py                       # Isolated HOME smoke tests for npx installs
```

## Validation and Tests

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_package.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/export_gemini_skill.py --check
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python3 tests/install_smoke.py
```

## License

Released under the [MIT License](LICENSE).

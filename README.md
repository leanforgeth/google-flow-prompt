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

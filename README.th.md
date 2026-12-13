# google-flow-prompt

**ภาษา:** [English](README.md) | ภาษาไทย

Agent Skill กลางสำหรับเขียนพรอมต์พร้อมวางบน **Google Flow** (ค่าเริ่มต้น **Veo 3.1 Lite** ประหยัดเครดิต พร้อมรองรับ **Omni Flash 1.2** และ **Nano Banana 2**) เลือกระดับเกรดงานถ่ายและความเรียลได้ 4 ระดับ (`มือสมัครเล่น` / `พอใช้ได้` / `ดี` / `มืออาชีพ` เพื่อให้คลิป Affiliate หรือรีวิวป้ายยาดูสมจริงไม่หลอกตาแบบ AI) มาพร้อมรอบคำถามคัดกรองสั้น 1 รอบ โหมดหลักแนบตัวละคร 2 รอบ (`Ingredients` ไม่ต้องสร้างภาพต้นทุกช็อต ควบคู่ทางเลือกโหมดภาพต้น `Frames` และ `Text-to-Video` พร้อม `Tip` ท้ายคำตอบ) ฉาก 4 ชั้น มุมกล้อง เสียง 3 ชั้น บทพูดภาษาไทยที่สะอาด และนโยบายความปลอดภัยของ Google

พัฒนาและผ่านการทวนสอบจาก Lean Research Council (`RES-014` และ `RES-015`) โดยใช้โครงสร้างแพ็กเกจแบบ zero-dependency (Python 3.9+ stdlib และ Node >= 18 built-in)

## ติดตั้งผ่าน `npx`

รองรับการติดตั้งผ่าน `npx` ทั้ง 2 ช่องทางโดยตรงจาก GitHub:

### 1. ผ่าน `npx skills` (แนะนำ — ครอบคลุมหลายเอเจนต์)

```bash
# ติดตั้งแบบ global ให้ Codex, Claude Code และ Antigravity
npx skills add leanforgeth/google-flow-prompt -g -a codex claude-code antigravity -y

# หรือติดตั้งเฉพาะโปรเจกต์ปัจจุบัน
npx skills add leanforgeth/google-flow-prompt -a codex claude-code -y
```

### 2. ผ่านตัวติดตั้ง CLI ของแพ็กเกจโดยตรง (`npx github:...`)

```bash
# ติดตั้งเฉพาะโปรเจกต์ปัจจุบัน (ค่าเริ่มต้น: agents และ claude-code)
npx github:leanforgeth/google-flow-prompt

# ติดตั้งแบบ global ให้หลายเอเจนต์พร้อมกัน
npx github:leanforgeth/google-flow-prompt --global --agent codex claude-code antigravity cursor

# ดูรายการไฟล์ในแพ็กเกจ หรือทดสอบแบบไม่แก้ไฟล์จริง
npx github:leanforgeth/google-flow-prompt --list
npx github:leanforgeth/google-flow-prompt --global --dry-run
```

หมายเหตุสำหรับ Codex แบบ global: หากไม่ได้ตั้งตัวแปร `CODEX_HOME` ตัวติดตั้งจะวางสกิลที่ `~/.agents/skills/google-flow-prompt` ให้ตรงกับ `skills` CLI แต่หากตั้ง `CODEX_HOME` ไว้ จะติดตั้งที่ `$CODEX_HOME/skills/google-flow-prompt`

## รองรับหลายแพลตฟอร์ม

- **Claude Code / Cursor:** มี manifest พร้อมใช้งานที่ `.claude-plugin/{plugin,marketplace}.json` และ `.cursor-plugin/plugin.json`
- **Codex:** มีค่าแนะนำการใช้งานที่ `skills/google-flow-prompt/agents/openai.yaml`
- **Gemini Skills (`.zip`):** ส่งออกไฟล์ `.zip` ที่สะอาดและได้ค่าแฮชตรงกันทุกครั้งด้วยคำสั่ง:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/export_gemini_skill.py
```

ไฟล์ที่ได้จะอยู่ที่ `dist/google-flow-prompt-gemini-skill.zip` (มีเฉพาะ `SKILL.md` และ `references/*.md` ไม่ติดสคริปต์หรือไฟล์ชั่วคราว)

## ตัวตรวจพรอมต์อัตโนมัติ (`check_flow_prompt.py`)

ตรวจพรอมต์ได้ทั้งแบบเอกสารหลายช็อตและแบบพรอมต์เดี่ยว (`--raw`) ด้วย Python 3.9+ โดยไม่ต้องติดตั้งไลบรารีเพิ่ม:

```bash
# ตรวจไฟล์ผลลัพธ์จากสกิล (Exit 0 = PASS, 1 = WARN, 2 = HARD_BLOCK)
python3 skills/google-flow-prompt/scripts/check_flow_prompt.py output.md

# โหมดเคร่งครัด (เลื่อน WARN เป็น Exit 2) และส่งออก JSON
python3 skills/google-flow-prompt/scripts/check_flow_prompt.py output.md --strict --json

# ตรวจพรอมต์เดี่ยวที่คัดลอกมาวางตรง ๆ บน Veo 3.1 Lite (ระบุ --tier amateur|decent|good|pro เพิ่มได้)
python3 skills/google-flow-prompt/scripts/check_flow_prompt.py prompt.txt --raw --model veo31-lite --tier amateur
```

## โครงสร้างคลัง

```text
.
├── bin/google-flow-prompt.mjs                 # CLI ติดตั้งผ่าน npx (Node >= 18 built-in)
├── skills/google-flow-prompt/
│   ├── SKILL.md                               # คู่มือหลักของสกิล (< 12,000 bytes)
│   ├── LICENSE                                # MIT License
│   ├── agents/openai.yaml                     # ค่าตั้งต้นสำหรับ Codex
│   ├── references/
│   │   ├── flow-models-and-modes.md           # รุ่นโมเดล โหมด สิทธิ์ @Voice และ Extend
│   │   ├── genres-camera-and-json.md          # ระดับความเรียล 4 เกรด ฉาก 4 ชั้น กล้อง และ Compact Format-A JSON
│   │   ├── dialogue-and-audio.md              # เสียง 3 ชั้น บทพูดไทย งบพยางค์ และป้ายข้อความ
│   │   └── policy-and-troubleshooting.md      # นโยบาย Google การปรับคำ และแก้คลิปเสียงหาย
│   └── scripts/check_flow_prompt.py           # ตัวตรวจพรอมต์แบบ Python stdlib ล้วน
├── scripts/
│   ├── validate_package.py                    # ตรวจโครงสร้างสกิลและ manifest ครบทุกจุด
│   └── export_gemini_skill.py                 # ส่งออกไฟล์ .zip สำหรับ Gemini Skills
└── tests/
    ├── fixtures/cases.json                    # ชุดทดสอบตัวตรวจทั้งกรณีผ่าน เตือน และบล็อก
    ├── test_google_flow_prompt.py             # Unit tests
    └── install_smoke.py                       # Smoke test การติดตั้งผ่าน npx แบบแยก HOME
```

## การตรวจสอบและทดสอบ

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_package.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/export_gemini_skill.py --check
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python3 tests/install_smoke.py
```

## สัญญาอนุญาต

เผยแพร่ภายใต้สัญญาอนุญาต [MIT](LICENSE)

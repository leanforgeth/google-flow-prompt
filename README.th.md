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

## การตั้งค่าเบื้องต้นและวิธีใช้งาน

### 1. ตั้งค่าหน้าเว็บ Google Flow ก่อนเริ่มใช้งาน

1. เปิดหน้าเว็บ Google Flow (`https://labs.google/fx/tools/flow`) สร้างโปรเจกต์ใหม่ แล้วเลือกอัตราส่วนภาพ (`9:16` แนวตั้งสำหรับ TikTok, Shopee Video, Reels หรือ Shorts และ `16:9` แนวนอนสำหรับ YouTube หรือหนังสั้น)
2. กดเข้า **Settings** แล้ว **ปิด `Return silent videos`** เพื่อให้บทพูดภาษาไทย เสียงประกอบ (SFX) และเสียงบรรยากาศออกครบ
3. เลือกรุ่นโมเดลให้ตรงกับงาน:
   - **Veo 3.1 Lite** (ค่าเริ่มต้น ประหยัดเครดิต): โหมด `Ingredients` รองรับ `8s` เท่านั้น ส่วน `Frames` และ `Text-to-Video` รองรับ `4s`, `6s`, `8s`
   - **Omni Flash 1.2**: เลือกเมื่อต้องการล็อกเสียง `@Voice` (เฉพาะโหมด `Ingredients`), ต่อคลิป `Extend` (`<= 10s`), `V2V` หรือกำหนดความยาวอิสระ `3–15s`

### 2. วิธีเรียกใช้สกิลในเอเจนต์

เรียกผ่าน `/google-flow-prompt` (Claude Code, Antigravity, Gemini CLI) หรือ `$google-flow-prompt` (Codex) ได้ 2 แบบ:

- **แบบให้สกิลถามตั้งค่า 1 รอบ (สำหรับโจทย์สั้น ๆ):** พิมพ์โจทย์คร่าว ๆ ได้เลย สกิลจะถามเช็กตั้งค่า 3 ข้อในรอบเดียว ได้แก่ (1) เนื้อเรื่อง บทพูด และระดับความเรียล (2) สัดส่วนภาพและรุ่นโมเดล (3) โหมดงาน ภาพตัวละครหรือสินค้าที่มีอยู่แล้ว และตัวเลือกแนบวิธีตั้งค่าหน้าเว็บ Flow หากต้องการใช้ค่าแนะนำให้ตอบ `"ตามค่าเริ่มต้น"` ได้ทันที
- **แบบสั่งรวดเดียว (ข้ามรอบถาม):** ระบุระดับความเรียล สัดส่วน รุ่นโมเดล และแจ้งว่ามีภาพสินค้าหรือภาพตัวละครอยู่แล้ว สกิลจะออกพรอมต์พร้อมคัดลอกให้ทันที

```text
# ตัวอย่างที่ 1: คลิปป้ายยา Affiliate ที่มีภาพสินค้าอยู่แล้ว (ข้ามรอบที่ 1 ไปยิงช็อตวิดีโอเลย)
/google-flow-prompt ทำคลิปป้ายยา TikTok 9:16 แก้วเก็บความเย็นสีเบจสูง 14 ซม. 2 ช็อต โทนมือสมัครเล่น เน้นเรียลไม่ดู AI รุ่น Veo 3.1 Lite โหมด Ingredients 8 วินาที มีภาพสินค้าแล้ว มีบทพูดไทย

# ตัวอย่างที่ 2: หนังสั้น 2 รอบตั้งแต่เริ่ม (สร้างภาพตัวละครรอบที่ 1 -> ยิงช็อตวิดีโอรอบที่ 2)
/google-flow-prompt หนังสั้นร้านกาแฟคืนฝนตก 3 ช็อต 16:9 โทนมืออาชีพ รุ่น Veo 3.1 Lite โหมด Ingredients 2 รอบ ขอวิธีตั้งค่าหน้าเว็บ Flow เบื้องต้นด้วย

# ตัวอย่างที่ 3: คลิปรีวิวหลายช็อตแบบล็อกเสียงตัวละครด้วย @Voice บน Omni Flash 1.2
$google-flow-prompt รีวิวสกินแคร์ 2 ช็อต 9:16 โทนดี รุ่น Omni Flash 1.2 โหมด Ingredients ใช้ @Voice ช็อตละ 10 วินาที
```

### 3. ลำดับการนำพรอมต์ไปวางใน Google Flow (2 รอบมาตรฐาน)

1. **รอบที่ 1 — สร้างหรือเตรียมภาพอ้างอิง (`Nano Banana 2`):** นำพรอมต์ `Nano Banana 2 · Still` ไปเจนในเครื่องมือภาพนิ่งของ Flow ด้วยสัดส่วนและระดับความเรียลเดียวกับวิดีโอ แล้วเลือกภาพตัวละครที่ชอบ (ข้ามขั้นตอนนี้ได้ทันทีหากมีภาพตัวละครหรือภาพสินค้าอยู่แล้ว)
2. **รอบที่ 2 — ยิงช็อตวิดีโอตรง (`Ingredients` ค่าเริ่มต้น):** สลับโหมดใน Flow เป็น **`Ingredients`** แนบภาพตัวละครหรือสินค้าตามที่ระบุบนหัวบล็อก (`แนบ: ตัวละคร 1`) แล้ววางพรอมต์ช็อต 1 และช็อต 2 ทีละบล็อก (ค่าเริ่มต้นเป็น Labeled Structured Prose หรือขอ Compact Format-A JSON เพิ่มได้) หากต้องการคุมผังห้องหรือสัดส่วนวัตถุชิ้นเล็กให้เป๊ะข้ามช็อต หรือใช้คลิป `4s`/`6s` บน Veo 3.1 Lite ให้สั่งสกิลเปลี่ยนเป็นโหมดภาพต้น **`Frames`**

### 4. ตารางเลือกระดับเกรดงานถ่ายและความเรียล 4 ระดับ

เลือกระดับความเรียลให้ตรงลักษณะงานเพื่อให้คลิปดูเหมือนคนถ่ายจริง ไม่หลอกตาแบบ AI:

| ระดับ (TH / EN) | งานที่เหมาะและค่าเริ่มต้น | กล้องและเลนส์ | แสง ผิวคน และเสียง |
|---|---|---|---|
| **มือสมัครเล่น** (`Amateur`) | คลิปป้ายยา Affiliate เน้นเรียลสุด รีวิวจากคนใช้จริง ถ่ายสดหน้าร้าน | เลนส์มือถือ `24mm–26mm` ชัดลึกทั้งภาพ เฟรมเยื้องศูนย์เล็กน้อย มือขยับเบา ๆ | ไฟเพดานห้องหรือแสงหน้าต่างตามสภาพจริง ผิวจริงเห็นรูขุมขนและรอยยับเสื้อ เสียงไมค์มือถือพร้อมเสียงห้องจริง |
| **พอใช้ได้** (`Decent`) | **ค่าเริ่มต้นงาน Affiliate / UGC** คนขายตั้งมือถือพิงของหรือใช้ขาตั้งเล็ก | เลนส์มือถือ `26mm–28mm` ตั้งนิ่งบนขาตั้งโต๊ะ มุมตรงไปตรงมา | แสงหน้าต่างหรือไฟห้องช่วย โต๊ะเรียบร้อยระดับใช้งานจริง (`Clean Everyday Realism`) เสียงอัดในห้องชัด |
| **ดี** (`Good`) | **ค่าเริ่มต้นงานทั่วไป** ครีเอเตอร์สายรีวิว วล็อก และคลิปสาธิต | เลนส์ `28mm–35mm` ฉาก 4 ชั้นมีมิติ เดินกล้องนุ่มนวล | แสงธรรมชาติคัดทิศทางหรือไฟเสริมนุ่ม ยังเก็บเท็กซ์เจอร์ผิวจริง เสียงชัดระดับไมค์ปกเสื้อ |
| **มืออาชีพ** (`Pro`) | **ค่าเริ่มต้นหนังสั้น ดราม่า และโฆษณาแบรนด์** | เลนส์ `35mm–50mm` ละลายหลังนุ่ม (`shallow depth of field`) ขาตั้ง ดอลลี่ หรือกิมบอล | จัดไฟแยกตัวแบบชัดเจน (`key + rim/fill`) เซ็ตฉากเนี้ยบ ซาวด์ดีไซน์ 3 ชั้นคมกริบ |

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

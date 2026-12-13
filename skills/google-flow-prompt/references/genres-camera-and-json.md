# ฉาก มุมกล้อง ฟิสิกส์การเคลื่อนไหว และ Compact Format-A JSON

ป้ายระดับหลักฐาน: `[V]` ยืนยันจากเอกสารทางการ · `[E]` ผลทดลองจริงบน Flow · `[U]` แนวทางเชิงวิชาชีพที่รอทดสอบเพิ่มเติม

## 1. โครงสร้างฉาก 4 ชั้น (4-Layer Scene) `[U]`

เขียนรายละเอียดฉากเป็นภาษาอังกฤษกระชับเรียงจากหน้าไปหลัง:
1. **Foreground:** วัตถุใกล้เลนส์หรือพื้นผิวขอบเฟรม (เช่น ขอบโต๊ะไม้ ไอน้ำบาง ๆ) เพื่อสร้างมิติความลึก
2. **Midground (Subject):** ตัวละครหลัก ท่าทาง และวัตถุที่จับต้องจริง
3. **Background:** ฉากหลังที่นิ่งและสอดคล้องกับสถานที่ ไม่ใส่ฝูงชนเคลื่อนไหวซับซ้อนเกินจำเป็น
4. **Lighting & Atmosphere:** ทิศทางแสง อุณหภูมิสี และบรรยากาศ (เช่น `warm late-afternoon window light from camera left`, `soft rain streaks on glass`)

หมายเหตุด้านอารมณ์ภาพ (`D4`): คำบรรยายบรรยากาศอย่าง `weathered`, `worn`, `dusty`, `dimly lit`, `rainy dusk`, `noir` ใช้ได้ตามปกติ ไม่ต้องปรับให้สว่างจ้าทุกแนวเรื่อง

## 2. การเคลื่อนไหว กฎแยกโหมด `Ingredients` / `Frames` และสัดส่วนวัตถุ `[E]`

- **โหมด `Ingredients` (แนบภาพตัวละคร ไม่ใช้ภาพต้น — ค่าเริ่มต้น):** ไม่ต้องบรรยายใบหน้าหรือชุดที่อยู่ในภาพตัวละครซ้ำ (อ้างสั้น ๆ เช่น `Attached Character 1` พร้อมท่าทางและตำแหน่งยืน) **แต่ต้องเขียนฉาก 4 ชั้น (`Scene & Light`) ทิศแสง และ `Physical Scale Lock` (`cm`) ครบทุกช็อต** เพื่อกันฉากหลังและสัดส่วนวัตถุแกว่งข้ามช็อต
- **Motion-First ในโหมด `Frames` (มีภาพต้น):** เมื่อมีภาพต้นอยู่แล้ว ให้บรรยายเฉพาะสิ่งที่จะเปลี่ยนไป (ท่าทาง การหันหน้า แสงที่ขยับ กล้อง และเสียง) หลีกเลี่ยงการบรรยายเสื้อผ้าหรือหน้าตาซ้ำยาว ๆ เพราะทำให้โมเดลวาดหน้าใหม่จนเพี้ยน
- **Gross-Motor Action:** เลือกการเคลื่อนไหวช่วงกว้างที่เห็นชัด 1–2 จังหวะต่อช็อต (หยิบ ยก เท หัน เดินช้า ๆ) เลี่ยงงานละเอียดนิ้วมือถี่ ๆ อย่างการร้อยด้ายหรือพิมพ์เร็ว
- **Physical Scale Lock:** ระบุขนาดวัตถุขนาดเล็กเป็นเซนติเมตรเทียบมือหรือร่างกาย (เช่น `compact 40 cm child pajama jacket`, `9 cm ceramic espresso cup`) เพื่อไม่ให้โมเดลขยายขนาดวัตถุผิดสัดส่วน

## 3. คู่มือเลือกมุมกล้องข้ามแนวเรื่อง `[U]`

| แนวเรื่อง | ขนาดภาพ / เลนส์แนะนำ | การเคลื่อนกล้องที่นิ่ง (1 จังหวะต่อช็อต) |
|---|---|---|
| หนังสั้น / ดราม่า | Medium close-up `50mm`, shallow depth of field | `slow subtle push-in` หรือ `static tripod` |
| สาธิตสินค้า / ทำอาหาร | Overhead หรือ 45-degree tabletop `35mm` | `gentle handheld drift` หรือ `smooth dolly-in` |
| ไลฟ์สไตล์ / Vlog | Eye-level medium shot `28mm–35mm` | `steady chest-height handheld` |
| สารคดี / สถาปัตยกรรม | Wide establishing `24mm`, deep focus | `slow lateral pan left to right` |
| แอ็กชัน / กีฬา | Low-angle medium wide `24mm–35mm` | `smooth tracking shot alongside subject` |

## 4. ระดับเกรดงานถ่ายและความเรียล 4 ระดับ (Production & Realism Tiers) `[E]/[U]`

เลือกความเรียลให้ตรงงานเพื่อไม่ให้คลิปดูเป็นโฆษณาจัดเต็มหรือดูเป็น AI เกินจริง (โดยเฉพาะงาน Affiliate และรีวิวป้ายยาที่คนดูเชื่อถือคลิปถ่ายเองจากมือถือมากกว่า):

| ระดับ | งานที่เหมาะและค่าเริ่มต้น | กล้อง เลนส์ และการขยับ | แสงและฉาก | ภาพนิ่ง (`Nano Banana 2`) ผิวคน และเสียงไมค์ |
|---|---|---|---|---|
| **มือสมัครเล่น** (`Amateur`) | คลิปป้ายยา Affiliate เน้นเรียลสุด รีวิวจากคนใช้จริง ถ่ายสดหน้าร้าน | เลนส์มือถือมุมกว้าง `24mm–26mm` ชัดลึกทั้งภาพ เฟรมเยื้องศูนย์เล็กน้อย (`slightly off-center handheld smartphone framing`) มือขยับเบา ๆ (`natural handheld micro-sway`) | ไฟเพดานห้องหรือแสงหน้าต่างตามสภาพจริง (`overhead LED ceiling light`, `mixed bulb and window daylight`) มีเงาตกกระทบ โต๊ะหรือห้องใช้งานจริงที่มีของประจำวันวางพอดี 1–2 ชิ้น | ภาพต้นต้องใช้เลนส์มือถือ `24mm–26mm` ชัดลึกในห้องจริง ผิวจริงเห็นรูขุมขน ไรผม รอยยับเสื้อ (`visible pores, subtle facial asymmetry, natural fabric creases`) เสียงเข้าไมค์มือถือพร้อมเสียงบรรยากาศห้องจริง |
| **พอใช้ได้** (`Decent`) | **ค่าเริ่มต้นงาน Affiliate / UGC / ขายของทั่วไป** คนขายตั้งมือถือพิงของหรือใช้ขาตั้งเล็กถ่ายเอง | เลนส์มือถือ `26mm–28mm` ตั้งนิ่งบนขาตั้งโต๊ะ มุมตรงระดับสายตาหรือก้ม 45 องศา กล้องนิ่งหรือแพนเบา ๆ | หันหน้าหาแสงหน้าต่างหรือเปิดไฟห้องช่วย โต๊ะจัดเก็บเรียบร้อยระดับใช้งานจริง (`Clean Everyday Realism`) | ภาพต้นใช้เลนส์มือถือ `26mm–28mm` แสงหน้าต่างหรือไฟบ้าน ผิวจริงสะอาดตา เสียงพูดชัดระดับอัดในห้องเงียบพร้อมเสียงหยิบจับของจริง |
| **ดี** (`Good`) | **ค่าเริ่มต้นงานทั่วไป** ครีเอเตอร์สายรีวิว วล็อก หรือคลิปสาธิตที่จัดมุมกล้องเป็น | เลนส์ `28mm–35mm` จัดฉาก 4 ชั้นชัดเจน กล้องเดินนุ่ม (`gentle handheld drift`, `slow smooth push-in`) แยกมิติตื้นกำลังดีโดยไม่ละลายหลังจนหลอกตา | แสงธรรมชาติคัดทิศทางหรือไฟซอฟต์บ็อกซ์เล็กช่วยลบเงาแข็ง ฉากคุมโทนสะอาดตา | ภาพต้นคุมแสงและองค์ประกอบดีแต่ยังเก็บเท็กซ์เจอร์ผิวจริง เสียงคมชัดเหมือนติดไมค์ปกเสื้อ (`clear dry close-mic speech`) |
| **มืออาชีพ** (`Pro`) | **ค่าเริ่มต้นหนังสั้น ดราม่า และโฆษณาแบรนด์** | เลนส์ `35mm–50mm` ละลายหลังนุ่ม (`shallow depth of field`) ขาตั้งนิ่งกริบ ดอลลี่ หรือกิมบอล (`slow smooth dolly-in`, `smooth tracking shot`) | จัดไฟแยกตัวแบบจากฉากหลัง (`key + rim/fill light`) คุมอุณหภูมิสีและบรรยากาศเนี้ยบทุกจุด | ภาพต้นระดับสตูดิโอหรือภาพยนตร์ งานเสียง 3 ชั้นคมกริบ |

### กฎกันภาพหลอกตาแบบ AI (Anti-AI Look & Continuity Guardrails) `[E]/[U]`

1. **ล็อกเกรดเดียวกันตั้งแต่ภาพนิ่งถึงวิดีโอ:** ในระดับ `มือสมัครเล่น` และ `พอใช้ได้` พรอมต์ภาพตัวละครหรือภาพต้น (`Nano Banana 2`) ต้องใช้เลนส์มือถือ `24mm–28mm` ชัดลึก แสงไฟบ้านหรือแสงหน้าต่าง และผิวจริงเหมือนกัน ห้ามใช้ `50mm portrait` หรือ `neutral studio backdrop` แล้วค่อยตัดเข้าช็อตมือถือ
2. **ห้ามจำลองความบ้าน ๆ ด้วยคำลดคุณภาพไฟล์:** ห้ามใส่คำอย่าง `low quality`, `blurry`, `out of focus`, `pixelated`, `shaky cam`, `heavy camera shake`, `bad lighting`, `messy cluttered`, `filthy` หรือ `grimy` ในส่วนบรรยายภาพ เพราะโมเดลวิดีโอจะวาดนิ้วเบี้ยวและรูปทรงสินค้าเพี้ยน ให้คุมความเรียลด้วยระยะเลนส์มือถือ `24mm–28mm` ชัดลึก แสงไฟบ้านจริง เฟรมเยื้องศูนย์เล็กน้อย และเท็กซ์เจอร์ผิวจริงแทน
3. **ตัดคำฝั่งสตูดิโอออกเมื่อเลือก `มือสมัครเล่น` หรือ `พอใช้ได้`:** เลี่ยง `cinematic`, `studio lighting`, `three-point lighting`, `studio backdrop`, `shallow depth of field`, `creamy bokeh`, `85mm`, `dolly-in` และ `gimbal` (และเลี่ยง `50mm portrait`, `softbox lighting`, `rim light` ในระดับ `มือสมัครเล่น`)

### ตัวอย่างพรอมต์ Affiliate โทน `มือสมัครเล่น` (Turn 1 ภาพตัวละคร + Turn 2 ยิงช็อตตรง) `[E]/[U]`

```markdown
**ตัวละคร 1 · Nano Banana 2 · Still · มือสมัครเล่น · 9:16**
```text
Candid smartphone portrait of a 28-year-old Thai woman in a soft grey cotton t-shirt sitting at a tidy wooden home desk, natural unretouched complexion with visible pores, subtle facial asymmetry, loose shoulder-length black hair with natural stray strands, slight fabric creases, shot on 26mm smartphone lens with deep focus across the room, mixed overhead LED ceiling light and side window daylight, everyday shelf and coffee mug in background.
```

ก่อนกดสร้างบน Flow: ตรวจ Settings -> ปิด Return silent videos

**ช็อต 1 · Veo 3.1 Lite · Ingredients · มือสมัครเล่น · 9:16 · 8s** (แนบ: ตัวละคร 1)
```text
Subject & Action: Attached Character 1 sitting at the wooden home desk, lifting a 14 cm matte beige insulated tumbler toward the phone lens with a casual honest smile while tapping the lid gently.
Scene & Light: Foreground edge of lived-in wooden desk with a plain notebook; tidy everyday home desk in midground; ordinary painted wall and shelf in deep-focus background; mixed overhead LED room light and side window daylight with natural contact shadows.
Camera: Slightly off-center eye-level 26mm smartphone handheld shot, deep focus across frame, subtle natural handheld micro-sway.
Audio: Natural friendly 28-year-old Thai woman voice on close smartphone mic says: "แก้วใบนี้จับถนัดมือดี เก็บเย็นนานไม่มีไอน้ำเกาะโต๊ะค่ะ" SFX: light plastic lid tap on wood. Ambient: faint indoor home air and distant street hum.
Avoid: subtitles, captions, on-screen text, watermark, logo
```
```

## 5. โครงสร้าง Compact Format-A JSON (ใช้เมื่อผู้ใช้ขอเท่านั้น) `[E]`

ใช้เมื่อผู้ใช้ต้องการ JSON หรือคุมสนามข้อมูลอย่างเป็นระบบใน `Veo 3.1 Lite` (คุมรวมไม่เกิน `720` heuristic tokens) หรือ `Omni Flash 1.2`:

- วางคีย์ `"audio"` ไว้ใน **3 คีย์ระดับบนสุดแรก** (`key index <= 2`, ไม่เกินบรรทัดที่ 4 ใน JSON มาตรฐาน) เพื่อให้โมเดลอ่านสัญญาณเสียงก่อนรายละเอียดอื่น `[E]`
- ห้ามใช้คีย์ที่มักทำให้เสียงหลุดหรือสับสนบน Veo เช่น `"ambientAudio"`, `"ambientSound"`, `"soundEffects"`, `"voiceover"`, `"roomTone"`, `"silence"`, `"negativePrompt"` `[E]`
- แยกคีย์ negative ตามรุ่นโมเดลอย่างชัดเจน:
  - **Veo 3.1 Lite:** ใช้คีย์ `"avoid"` ใส่คำนามเดี่ยวคั่นด้วยจุลภาคไม่เกิน 5 รายการ และห้ามใส่คำปฏิเสธ (`no`, `not`, `don't`, `without`)
  - **Omni Flash 1.2:** ใช้คีย์ `"constraints"` เขียนประโยคธรรมชาติ (`"In a single continuous shot, no scene cuts. No subtitles, no captions, no on-screen text, no watermark."`)

### ตัวอย่าง Compact Format-A JSON สำหรับ Veo 3.1 Lite (`<= 720` tokens)

```json
{
  "style": "Warm natural-light Thai craft demo, crisp 4K realism, true-to-life skin and ceramic textures",
  "camera": "45-degree medium tabletop 35mm shot, steady tripod with gentle push-in",
  "audio": "Friendly 30-year-old Thai woman voice says: \"ถ้วยใบนี้ปั้นมือทีละใบ จับถนัดมือมากเลยค่ะ\" SFX: soft ceramic clink on wooden table. Ambient: light morning birds outside.",
  "subject": "30-year-old Thai potter in olive linen apron turning a 10 cm matte clay cup smoothly with both hands",
  "scene": "Sunlit wooden workshop table, blurred shelves of stoneware in warm morning backlight",
  "avoid": "subtitles, captions, on-screen text, watermark, logo"
}
```

### ตัวอย่าง Compact Format-A JSON สำหรับ Omni Flash 1.2

```json
{
  "style": "Cinematic moody Thai drama, soft rainy dusk lighting, natural 35mm film grain",
  "camera": "Medium close-up 50mm lens, slow smooth push-in",
  "audio": "Calm warm 32-year-old Thai man voice says: \"ร้านนี้เปิดมายี่สิบเอ็ดปีแล้วนะ ค่อยค่อยชงเบาเบาเถอะ\" SFX: gentle hot water pour into glass dripper. Ambient: steady rain tapping windowpane.",
  "subject": "32-year-old Thai barista in weathered navy linen shirt pouring coffee steadily",
  "scene": "Dimly lit wooden cafe counter, rain-streaked glass window behind him",
  "constraints": "In a single continuous shot, no scene cuts. No subtitles, no captions, no on-screen text, no watermark."
}
```

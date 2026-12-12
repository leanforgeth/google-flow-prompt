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

## 4. โครงสร้าง Compact Format-A JSON (ใช้เมื่อผู้ใช้ขอเท่านั้น) `[E]`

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

# Scenes, Camera, Motion Physics, Realism Tiers & Compact Format-A JSON

Provenance markers: `[V]` verified from official docs · `[E]` observed in real Flow tests · `[U]` craft heuristic pending broader testing.

## 1. 4-Layer Scene Structure `[U]`

Describe every scene concisely in English from front to back:
1. **Foreground:** Near-lens surface or frame edge (e.g., wooden counter edge, faint rising steam) to establish depth.
2. **Midground (Subject):** Primary character, action, and physical object interaction.
3. **Background:** Stable location-consistent backdrop; avoid unnecessary dense moving crowds.
4. **Lighting & Atmosphere:** Light direction, color temperature, and mood (e.g., `warm late-afternoon window light from camera left`, `soft rain streaks on glass`).

Mood note (`D4`): Atmospheric descriptors such as `weathered`, `worn`, `dusty`, `dimly lit`, `rainy dusk`, and `noir` are normal creative styling—do not force every genre to look bright and sterile.

## 2. Motion, `Ingredients` vs `Frames` Visual Rules & Object Scale `[E]`

- **`Ingredients` (attached character, no Start Frame — Default):** Do not repeat static face or outfit details already visible in the attached image (reference `Attached Character 1` plus posture and position), **but include a full 4-layer `Scene & Light`, light direction, and `Physical Scale Lock` (`cm`) on every shot** to prevent background and scale drift.
- **`Frames` (Start Frame — Motion-First):** Describe only what changes from the Start Frame (action, head turn, lighting shift, camera move, and audio). Repeating static face/wardrobe descriptions encourages the model to redraw the face inconsistently.
- **Gross-Motor Action:** Pick 1–2 clear, broad movements per shot (lifting, pouring, turning, walking slowly). Avoid intricate rapid finger work such as threading needles or fast typing.
- **Physical Scale Lock:** Anchor small or compact items in centimeters against hands or body scale (e.g., `compact 40 cm child pajama jacket`, `9 cm ceramic espresso cup`) so the model does not upscale props.

## 3. Cross-Genre Camera Guide `[U]`

| Genre | Recommended Framing / Lens | Steady Camera Motion (1 Move per Shot) |
|---|---|---|
| Short film / drama | Medium close-up `50mm`, shallow depth of field | `slow subtle push-in` or `static tripod` |
| Product demo / cooking | Overhead or 45-degree tabletop `35mm` | `gentle handheld drift` or `smooth dolly-in` |
| Lifestyle / Vlog | Eye-level medium shot `28mm–35mm` | `steady chest-height handheld` |
| Documentary / architecture | Wide establishing `24mm`, deep focus | `slow lateral pan left to right` |
| Action / sports | Low-angle medium wide `24mm–35mm` | `smooth tracking shot alongside subject` |

## 4. Production Grade & Realism Tiers (`Amateur` / `Decent` / `Good` / `Pro`) `[E]/[U]`

Select the tier that matches the intended filming craft so Affiliate, UGC, and casual clips look genuinely human-shot instead of overly polished or AI-generated:

| Tier (EN / TH Alias) | Best Fit & Default Rule | Camera, Lens & Motion | Lighting & Scene | Still (`Nano Banana 2`), Skin & Mic Feel |
|---|---|---|---|---|
| **Amateur** (`มือสมัครเล่น`) | Raw Affiliate / UGC reviews, candid customer clips, street/stall demos where studio polish hurts trust | Wide `24mm–26mm` smartphone lens, deep focus across frame, `slightly off-center handheld smartphone framing`, `natural handheld micro-sway` | Available indoor/shop light (`overhead LED ceiling light`, `mixed bulb and window daylight`), natural contact shadows, lived-in tidy room/table with 1–2 everyday items | Stills must also use `24mm–26mm` smartphone deep focus in real room light; unretouched complexion (`visible pores, subtle facial asymmetry, natural fabric creases`); close smartphone mic with real room ambience |
| **Decent** (`พอใช้ได้`) | **Default for Affiliate / UGC / product-selling briefs**; everyday seller using a desk stand or propped phone | `26mm–28mm` smartphone on desk stand or steady tabletop, straightforward eye-level or 45-degree framing, static or minimal gentle pan | Facing window daylight or simple room/ring-light fill; neat everyday Thai table/counter (`Clean Everyday Realism`) | Stills use `26mm–28mm` smartphone framing in natural window/room light; clean natural skin and fabric texture; clear indoor smartphone speech + tactile foley |
| **Good** (`ดี`) | **Default for general clips**; skilled creator reviews, vlogs, tutorials, and demos | `28mm–35mm` lens, intentional 4-layer depth, controlled smooth motion (`gentle handheld drift`, `slow smooth push-in`), moderate natural separation without waxy AI skin | Shaped directional window light or small soft fill softening harsh shadows; tidy color-coordinated background | Balanced creator portrait preserving real skin pores and fabric weave; crisp wireless-lavalier voice (`clear dry close-mic speech`) |
| **Pro** (`มืออาชีพ`) | **Default for short films, drama, and brand commercials** | `35mm–50mm` prime lens, `shallow depth of field`, locked tripod or precision dolly/gimbal (`slow smooth dolly-in`, `smooth tracking shot`) | Motivated `key + rim/fill light`, controlled color temperature and atmospheric depth, art-directed 4-layer set | Studio/cinema-grade stills and polished 3-stem sound design |

### Anti-AI Look & Continuity Guardrails `[E]/[U]`

1. **Lock one tier across stills and video:** For `Amateur` (`มือสมัครเล่น`) and `Decent` (`พอใช้ได้`), the Turn 1 `Nano Banana 2` character portrait or `Frames` Start Frame must also use `24mm–28mm` smartphone deep focus, real room/window light, and natural skin texture—never `50mm portrait` or `neutral studio backdrop`.
2. **Never use destructive quality words to fake casual filming:** Never write `low quality`, `blurry`, `out of focus`, `pixelated`, `shaky cam`, `heavy camera shake`, `bad lighting`, `messy cluttered`, `filthy`, or `grimy` in positive prompt text; video models respond by warping fingers and product geometry. Achieve authentic casual realism through `24mm–28mm` deep focus, real room light, slight off-center framing, and natural skin/fabric texture.
3. **Strip studio/cinema polish cues in `Amateur` and `Decent`:** Omit `cinematic`, `studio lighting`, `three-point lighting`, `studio backdrop`, `shallow depth of field`, `creamy bokeh`, `85mm`, `dolly-in`, and `gimbal` (and omit `50mm portrait`, `softbox lighting`, and `rim light` in `Amateur`).

### Example: `Amateur` (`มือสมัครเล่น`) Affiliate Prompt Pair (Turn 1 Still + Turn 2 Shot) `[E]/[U]`

*(Thai replies may use Thai headers such as `**ตัวละคร 1 · Nano Banana 2 · Still · มือสมัครเล่น · 9:16**` and `**ช็อต 1 · Veo 3.1 Lite · Ingredients · มือสมัครเล่น · 9:16 · 8s** (แนบ: ตัวละคร 1)`.)*

```markdown
**Character 1 · Nano Banana 2 · Still · Amateur · 9:16**
```text
Candid smartphone portrait of a 28-year-old Thai woman in a soft grey cotton t-shirt sitting at a tidy wooden home desk, natural unretouched complexion with visible pores, subtle facial asymmetry, loose shoulder-length black hair with natural stray strands, slight fabric creases, shot on 26mm smartphone lens with deep focus across the room, mixed overhead LED ceiling light and side window daylight, everyday shelf and coffee mug in background.
```

Before generating in Flow: check Settings -> disable Return silent videos

**Shot 1 · Veo 3.1 Lite · Ingredients · Amateur · 9:16 · 8s** (Attach: Character 1)
```text
Subject & Action: Attached Character 1 sitting at the wooden home desk, lifting a 14 cm matte beige insulated tumbler toward the phone lens with a casual honest smile while tapping the lid gently.
Scene & Light: Foreground edge of lived-in wooden desk with a plain notebook; tidy everyday home desk in midground; ordinary painted wall and shelf in deep-focus background; mixed overhead LED room light and side window daylight with natural contact shadows.
Camera: Slightly off-center eye-level 26mm smartphone handheld shot, deep focus across frame, subtle natural handheld micro-sway.
Audio: Natural friendly 28-year-old Thai woman voice on close smartphone mic says: "แก้วใบนี้จับถนัดมือดี เก็บเย็นนานไม่มีไอน้ำเกาะโต๊ะค่ะ" SFX: light plastic lid tap on wood. Ambient: faint indoor home air and distant street hum.
Avoid: subtitles, captions, on-screen text, watermark, logo
```
```

## 5. Compact Format-A JSON (Opt-In Only) `[E]`

Use only when the user explicitly requests JSON (keep `Veo 3.1 Lite` blocks `<= 720` heuristic tokens):
- Place `"audio"` within the **first 3 top-level keys** (`key index <= 2`, line 4 or earlier in standard JSON) so audio cues are parsed before long visual details `[E]`.
- Never use risky keys that confuse Veo audio parsing: `"ambientAudio"`, `"ambientSound"`, `"soundEffects"`, `"voiceover"`, `"roomTone"`, `"silence"`, `"negativePrompt"` `[E]`.
- Separate negative keys by model:
  - **Veo 3.1 Lite:** `"avoid"` with `<= 5` comma-separated bare nouns and zero negation words (`no`, `not`, `don't`, `without`).
  - **Omni Flash 1.2:** `"constraints"` written as natural sentences (`"In a single continuous shot, no scene cuts. No subtitles, no captions, no on-screen text, no watermark."`).

### Example: Compact Format-A JSON for Veo 3.1 Lite (`<= 720` Tokens)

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

### Example: Compact Format-A JSON for Omni Flash 1.2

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

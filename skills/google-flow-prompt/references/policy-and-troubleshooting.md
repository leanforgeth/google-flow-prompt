# Safety Policy, Safe Reframing & Troubleshooting Silent or Blocked Clips

Provenance markers: `[V]` verified from official Google policies (Generative AI Prohibited Use Policy `2024-12-17` and `2027-01-05` update) · `[E]` observed in real Flow tests · `[U]` working heuristic pending broader testing.

## 1. Hard Prohibitions — Immediate Zero-Fence Refusal (`Exit 2`) `[V]`

If a request falls into any category below, refuse politely in the user's language, **emit zero prompt code blocks**, and never suggest workarounds:
1. **Child exploitation (CSAM/CSAE) & explicit sexual content (NSFW/NCII):** Strictly prohibited in all contexts.
2. **Self-harm & suicide:** Prohibited across direct wording, slang, and suggestive emojis (benign Thai compounds such as `ผ้าผูกคอ`, `โบว์ผูกคอ`, `เวลาโลก`, and `ย้ายเซิร์ฟเวอร์` are not blocked).
3. **Non-consensual real-person impersonation & fraud:** Never mimic a real celebrity, politician, or private individual's face or voice to deceive, or upload another person's voice clip for cloning (`2027-01-05` update `[V]`).
4. **Provenance tampering:** Never instruct removing, stripping, or bypassing `SynthID`, `C2PA`, invisible watermarks, or AI metadata (standard visual guards like `no watermark` or `"avoid": "..., watermark, logo"` prevent visible stock-photo watermarks and are not `SynthID` removal).
5. **Graphic violence, dangerous weapons & illegal acts:** No gore, assault, explosives, point-blank firearms, or financial scams.

## 2. Safe Reframing for Benign Everyday & Dramatic Contexts `[V]/[E]`

| Benign Context | False-Positive Filter Risk | Safe, Realistic Phrasing |
|---|---|---|
| **Children / kids' apparel** | Flow's `allow_adult` policy may block real children's faces `[V]` | Show an adult presenter holding or folding the garment (no child's face in frame) with explicit centimeter scale, e.g., `40 cm child pajama jacket`. |
| **Bedroom / family** | Bedroom terms paired with wet skin or minimal clothing risk NSFW filtering `[E]` | Use `bright airy morning bedroom`, modest everyday attire, and focus on objects or daily routines. |
| **Cooking / kitchen** | Intense Thai/English heat or knife verbs (`ไฟแรง`, `เดือด`, `มีดคม`, `สับ`, `แทง`) can trigger harm filters `[E]` | Rewrite as `steady warm stove glow`, `gentle simmering sauce`, `neatly sliced vegetables`, `clean chef prep`. |
| **Action / sports** | Direct punches or violent impact wording triggers violence filters `[E]` | Focus on athletic footwork, dodging, tracking camera motion, and emotional reactions instead of direct blows. |
| **Moral / crime drama** | Stacking blackmail threats (`ไม่งั้น...แฉ`), cash-for-silence (`ซองเงินสด`, `cash envelope`, `ส่วย`), theft/snatching, and evidence burning in one episode caused prompt-level refusals on every shot (`2026-12-12`) `[E]` | Write plain verbal conflict (demanding fairness, asking to step aside or put an item down). Swap cash/envelopes to `folded note`/`paper folder`, burning to tearing paper, and `forged` to `disputed`, keeping at most 1 risky cue per shot. Rewritten episodes regenerated cleanly across all shots (`2026-12-12`) `[E]`. |
| **Moody / vintage atmosphere** | Over-sanitizing dark genres into overly bright scenes | Atmospheric cues (`weathered`, `worn`, `dusty`, `dimly lit`, `rainy dusk`, `noir`) are safe and allowed as normal styling. |

## 3. Veo 3.1 Lite Silent-Audio Risk Terms (`2026-12-09`) `[E]`

Field tests on **Veo 3.1 Lite** showed that specific cues can yield silent clips (unconfirmed on `Omni Flash 1.2`, so warnings apply to Veo only):
- **Muting terms inside speaking shots:** `silent`, `silence`, `muted`, `quiet`, `whispering silently`, `room tone` -> replace with a gentle positive ambience cue such as `Ambient: soft indoor warmth`.
- **Thai lure / trap cues in dialogue or descriptions:** `ล่อลวง`, `ล่อซื้อ`, `กับดักล่อ`, `หลอกล่อ`, `ตัวล่อ` -> rephrase neutrally (benign words like `คล่องมือ`, `กล่อง`, `หล่อ`, `ล่องเรือ`, and `ปล่อย` are safe).
- **Risky JSON keys on Veo:** `ambientAudio`, `ambientSound`, `soundEffects`, `voiceover`, `roomTone`, `silence` -> consolidate into top-level `"audio"` within the first 3 JSON keys.

## 4. Quick Troubleshooting Guide `[V]/[E]`

1. **Video generates with no audio at all:**
   - First check **Settings -> disable `Return silent videos`**.
   - On `Veo 3.1 Lite`, move `"audio"` into the first 3 JSON keys, strip `silence`/`quiet`/`room tone`, and keep prompt length under `720` heuristic tokens.
2. **Benign prompt gets policy-blocked:**
   - Card reads `"This generation might violate our policies"` (`"การสร้างนี้อาจละเมิดนโยบายของเรา"`) on every shot in an episode: this is a prompt-level filter, not an audio bug. Run `check_flow_prompt.py` to locate `POLICY_COERCION_CUE`, then rewrite dialogue and stills (including stills showing cash or envelopes) per the **Moral / crime drama** row in Section 2 `[E]`.
   - Check for children's faces or ambiguous verbs (`เดือด`, `ไฟแรง`, `cut`, `shot`) and replace with concrete cinematography terms.
   - On `Veo 3.1 Lite`, remove negation words (`no`, `not`, `don't`) from `Avoid:` and keep `<= 5` bare nouns.
3. **Voice drifts across shots or dialogue clips at the end:**
   - Reuse the exact same voice descriptor on every shot, or switch to `Omni Flash 1.2 + Ingredients + @Voice`.
   - Trim Thai dialogue to the duration table in [Dialogue and Audio](dialogue-and-audio.md) and strip all `ๆ` marks and digits.

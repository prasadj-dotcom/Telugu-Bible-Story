# HHBC Bible Story Videos - Video Generation Workflow

## Overview
This document outlines the workflow for generating the 3 Bible story videos (Noah's Ark, Jonah and the Whale, The Good Shepherd) from the existing scripts.

## Current Status
- ✅ All 3 story scripts created and in output directory:
  - `noah_script.md` (55s, 4 scenes)
  - `jonah_script.md` (45s, 4 scenes)
  - `good-shepherd_script.md` (45s, 4 scenes)
- ✅ All scripts match the style of `creation_script.md` and `prodigal-son_script.md`
- ✅ HHBC Logo available in `Reference/HHBC Logo.png`
- ⏳ Next: Generate narration, assets, and final videos

## Story Script Details

### Noah's Ark (noah_script.md)
- **Key Scripture**: Genesis 7:17
- **4 scenes** (55s total):
  1. Wickedness on earth (10s)
  2. Ark instruction (15s)
  3. Animals enter ark (15s)
  4. Rainbow covenant (15s)
- **Key visuals**: Ark, animals, rainbow

### Jonah and the Whale (jonah_script.md)
- **Key Scripture**: Jonah 1:17
- **4 scenes** (45s total):
  1. Flee to Tarshish (10s)
  2. Storm (10s)
  3. Thrown overboard/fish (10s)
  4. Prayer from fish (15s)
- **Key visuals**: Ship, storm, fish, underwater

### The Good Shepherd (good-shepherd_script.md)
- **Key Scripture**: John 10:11
- **4 scenes** (45s total):
  1. Watch at night (15s)
  2. Protect from wolf (10s)
  3. Carry lamb (10s)
  4. Lead to pastures (10s)
- **Key visuals**: Shepherd, flock, wolf, pastures

## Visual Style Specifications (All Stories)
- **Format**: 9:16 vertical video (1080x1920 pixels)
- **Frame rate**: 30fps
- **Duration**: 45-55 seconds per story
- **Color palette**: Warm colors (#ffecd2, #fcb69f, #ff8c42, #e53935)
- **Character style**: Rounded features, bright colors, expressive faces
- **Backgrounds**: Simplified biblical locations
- **Typography**: Noto Sans Telugu font for captions
- **Animation style**: 2D vector animation, smooth movements
- **Expressions**: Exaggerated emotions

## Audio/Narration Workflow

### Option 1: Edge-TTS (Local, Free)
```bash
# Generate Telugu narration for a scene
uvx edge-tts --text "యెFinance" --write-media narration.mp3 --voice <telugu-voice>
```

### Option 2: HeyGen (Paid, Higher Quality)
- Requires HeyGen API sign-in
- Access to 10k+ tracks and voices
- Voice Turbo for speech generation

### Recommended Approach
1. Use Edge-TTS locally for cost-effective Telugu narration
2. Select a clear, expressive Telugu neural voice
3. Generate separate audio files for each scene or one continuous narration
4. Include background music: Soft, inspirational instrumental

## Asset Creation Checklist

### Characters
- [ ] Design Telugu-style cartoon characters for each story
  - Noah: Noah, family members
  - Jonah: Jonah, sailors, fish
  - Good Shepherd: Shepherd, flock, wolf

### Backgrounds
- [ ] Create simplified biblical location backgrounds
  - Noah: Ancient city, ark, flood waters
  - Jonah: Ship deck, sea, underwater
  - Good Shepherd: Sheepfold, field, pastoral landscape

### Visual Effects
- [ ] Rainbow effect (Noah)
- [ ] Fish/whale swallowing effect (Jonah)
- [ ] Wolf threat effect (Good Shepherd)

## Video Generation Tools

### Recommended Tools (in order of preference)

1. **Adobe After Effects** - Professional 2D animation
   - Best for smooth vector animation
   - HHBC logo intro/watermark easy to add
   - Exact style match possible

2. **Blender + Grease Pencil** - Free, powerful
   - 3D + 2D hybrid capabilities
   - Good for character animation
   - Learning curve

3. **Canva/CapCut** - Easier, faster
   - Template-based animation
   - Good for quick production
   - Limited custom animation

4. **HyperFrames** - If available
   - `npx hyperframes generate` for video creation
   - Would need HeyGen sign-in and credits

## Production Workflow Steps (Per Story)

1. **Design phase** (1-2 days)
   - Create character designs and sheet
   - Design background assets
   - Determine color palette usage

2. **Animation phase** (2-3 days)
   - Storyboard each scene
   - Animate character movements
   - Add visual effects (rainbow, fish, etc.)

3. **Audio phase** (1 day)
   - Record/Telugu narration
   - Add background music
   - Mix audio levels

4. **Post-production** (1 day)
   - Add on-screen Telugu captions
   - Insert HHBC logo introduction
   - Add watermark
   - Export as MP4 (1080x1920, 30fps)

5. **Quality check** ( few hours)
   - Verify 9:16 aspect ratio
   - Check text readability on mobile
   - Verify HHBC branding

## HHBC Logo Integration

### Introduction (5-10 seconds)
- Fade in HHBC Logo at video start
- Optional: Short tagline or "HHBC Bible Stories"
- Fade out after introduction

### Water Mark
- Place HHBC logo in bottom-right corner
- 15-20% opacity for watermark effect
- Visible but not obstructive
- Consistent across all videos

## Export Specifications
- **Format**: MP4
- **Codec**: H.264
- **Resolution**: 1080x1920 pixels
- **Frame rate**: 30fps
- **Aspect ratio**: 9:16 vertical
- **Audio**: AAC, 44.1kHz
- **File size**: ~50-100MB per video (45-60s)

## Next Steps for User

1. **Choose animation tool** (After Effects, Blender, Canva)
2. **Generate Telugu narration** using Edge-TTS or hire human narrator
3. **Create visual assets** per script specifications
4. **Animate each scene** following the 4-scene storyboards
5. **Add HHBC logo** intro and watermark
6. **Export and upload** to YouTube Shorts

## Estimated Timeline
- **Per video**: 5-7 days total
- **All 3 videos**: 2-3 weeks (working in parallel)
- **Primary bottlenecks**: Animation quality, Telugu narration

## Troubleshooting
- If HeyGen credits are available: use `npx hyperframes media-use generate` for asset creation
- If TTS quality is poor: consider human narration or different voice
- If aspect ratio is wrong: ensure 1080x1920 throughout production
- If HHBC logo appears distorted: use the original PNG from Reference folder
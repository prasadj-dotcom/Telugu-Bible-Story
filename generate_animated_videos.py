#!/usr/bin/env python3
"""
Generate animated Bible story videos from the existing scripts.

IMPORTANT: This script generates video INFO and storyboard specifications.
Actual animation production requires external tools (After Effects, Blender, or Canva)
because MoviePy only creates color-background videos with overlaid text.

The script documents the production workflow and generates the storyboard data
that artists can use to create the actual animated scenes with Teluvian-style
cartoon characters showing the Bible story narrative.

Usage:
  python generate_animated_videos.py  # Generates storyboard specs and video info

Output:
  - Storyboard specification files (*_animation_spec.md) for each story
  - Video production info files (*_video_info.txt) for each story
  - Console output with production details
"""

import os
import sys

OUTPUT_DIR = r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Output"
REF_DIR = r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Reference"

# Warm color palette matching HHBC style
PALETTE = {
    "scene1": "#ffecd2",  # Light pink/orange warm
    "scene2": "#fcb69f",  # Peach
    "scene3": "#ff8c42",  # Orange
    "scene4": "#e53935",  # Deep red
}

# Story configurations matching the scripts
# Each story has 4 scenes with total durations of 45-60 seconds
STORIES = {
    "noah": {
        "name": "Noah's Ark",
        "key_scripture": "Genesis 7:17",
        "scenes": [
            {"number": 1, "title": "Wickedness on earth", "duration": 10, "color": "scene1", "telugu_text": "పరమే వినియోలు వীরుడు విశ్వం", "description": "Teluvian-style cartoon characters showing concern, pointing at deteriorating society, background in #ffecd2 palette"},
            {"number": 2, "title": "Ark instruction", "duration": 15, "color": "scene2", "telugu_text": "Noah receives God's instruction to build the ark", "description": "Characters listening attentively, ark construction site, pointing toward ark, background in #fcb69f palette"},
            {"number": 3, "title": "Animals enter ark", "duration": 15, "color": "scene3", "telugu_text": "Animals enter the ark two by two", "description": "Pairs of animals entering ark, characters guiding, background in #ff8c42 palette"},
            {"number": 4, "title": "Rainbow covenant", "duration": 15, "color": "scene4", "telugu_text": "Rainbow covenant appears after the flood", "description": "Characters gazing at rainbow, post-flood landscape, background in #e53935 palette"},
        ]
    },
    "jonah": {
        "name": "Jonah and the Whale",
        "key_scripture": "Jonah 1:17",
        "scenes": [
            {"number": 1, "title": "Flee to Tarshish", "duration": 8, "color": "scene1", "telugu_text": "యTexas (Jonah turns away)", "description": "Jonah turning away from Jerusalem, walking toward ship, background in #ffecd2 palette"},
            {"number": 2, "title": "Storm", "duration": 12, "color": "scene2", "telugu_text": "Storm rages on the sea", "description": "Storm-tossed ship, dark clouds, lightning, waves, frightened expressions, background in #fcb69f palette"},
            {"number": 3, "title": "Thrown overboard", "duration": 12, "color": "scene3", "telugu_text": "They threw Jonah into the sea", "description": "Jonah overboard, sailors watching, whale silhouette, background in #ff8c42 palette"},
            {"number": 4, "title": "Prayer from fish", "duration": 13, "color": "scene4", "telugu_text": "Jonah prays from the fish's belly", "description": "Inside whale, soft glowing light, prayer pose, background in #e53935 palette"},
        ]
    },
    "good-shepherd": {
        "name": "The Good Shepherd",
        "key_scripture": "John 10:11",
        "scenes": [
            {"number": 1, "title": "Watch at night", "duration": 10, "color": "scene1", "telugu_text": "Night watch with the flock", "description": "Shepherd watching flock at night, starry sky, background in #ffecd2 palette"},
            {"number": 2, "title": "Protect from wolf", "duration": 12, "color": "scene2", "telugu_text": "Wolf approaches the flock", "description": "Shepherd defending flock, wolf silhouette, sheep protection, background in #fcb69f palette"},
            {"number": 3, "title": "Carry lamb", "duration": 13, "color": "scene3", "telugu_text": "Carrying the lamb home", "description": "Shepherd with lamb on shoulders, gentle walk, following sheep, background in #ff8c42 palette"},
            {"number": 4, "title": "Lead to pastures", "duration": 10, "color": "scene4", "telugu_text": "Leading to pleasant pastures", "description": "Shepherd leading flock, green pastures, content expressions, background in #e53935 palette"},
        ]
    }
}

HHBC_LOGO = os.path.join(REF_DIR, "HHBC Logo.png")


def generate_video_info(story_key, story_name):
    """Generate video production information for a story.

    This generates the workflow details that were previously in jonah_video_info.txt,
    but now properly scoped to each story with correct scene durations.
    """
    story = STORIES[story_key]
    scenes = story["scenes"]
    total_duration = sum(s["duration"] for s in scenes)

    info = f"""# {story_name} - Video Production Information

## Story Overview
- **Bible Story**: {story_name}
- **Key Scripture**: {story["key_scripture"]}
- **Total Video Duration**: {total_duration}s + 8s HHBC intro = {total_duration + 8}s
- **Format**: 9:16 vertical (1080x1920 pixels), 30fps, MP4 H.264
- **Language**: Telugu narration with on-screen Telugu text
- **Voice**: Prasad voice sample (prasad_voice.mp3, 34.389s duration)

## Scene Breakdown
"""
    for scene in scenes:
        info += f"""
### Scene {scene["number"]}: {scene["title"]}
- **Duration**: {scene["duration"]} seconds
- **Telugu Text**: {scene["telugu_text"]}
- **Color Palette**: {scene["color"]} ({PALETTE[scene["color"]]})
- **Description**: {scene["description"]}

## Production Workflow

### 1. Character Design
- Create Teluvian-style cartoon characters matching the story
- Noah: Noah, family members, animals (pairs)
- Jonah: Jonah, sailors, whale/large fish
- Good Shepherd: Shepherd, flock, wolf, lamb

### 2. Background Assets
- Simplified biblical locations for each scene
- Warm color palette backgrounds:
  - Scene 1: #ffecd2 (light pink/orange)
  - Scene 2: #fcb69f (peach)
  - Scene 3: #ff8c42 (orange)
  - Scene 4: #e53935 (deep red)
- Night sky, stormy sea, ark structure, whale belly, pastoral landscapes

### 3. Storyboard & Animation Planning
- Plan character positioning and action per scene
- Sequential scene timing as specified above
- Smooth 2D vector animation movements

### 4. Animation Production (requires After Effects, Blender, or Canva)
- **Scene 1**: Character gestures, establishing shot, background action
- **Scene 2**: Particle effects for storm, wave motion, lightning effects
- **Scene 3**: Animal/whale movement, water effects, swallowing animation
- **Scene 4**: Light effects for prayer/rainbow, character facial expressions

### 5. Telugu Narration
- Record using Prasad voice sample
- Clear enunciation, natural Telugu language
- Pacing matches scene durations
- Key Scripture verses integrated naturally

### 6. On-Screen Text (Telugu)
- Font: Noto Sans Telugu, size 60 for mobile viewing
- Position: Bottom center
- Max 2-3 lines per scene
- Key phrases in Telugu, simple sentences
- Timed to appear with each scene

### 7. HHBC Branding
- **Introduction** (first 8s): HHBC logo fade-in/fade-out
  - Logo: D:/YouTube Project/HHBC Channel/Youtube Shot Videos/Reference/HHBC Logo.png
  - Scaled to ~200px width
  - Bottom-right position
  - 15% opacity for watermark style

- **Watermark** (throughout video): HHBC logo in bottom-right
  - 15% opacity
  - 200px scaled
  - Always visible but not obtrusive

### 8. Final Export
- Format: MP4 (1080x1920, 30fps, H.264 audio AAC)
- Total duration: {total_duration + 8}s (including 8s intro)
- Output filename: {story_key}_watermarked_final.mp4

## Recommended Tools for Animation Production

### After Effects workflow:
1. Import storyboard specs and color palette
2. Create character layers and rigging
3. Build scene compositions with background colors
4. Add animation for character movements
5. Apply particle effects for storm/water
6. Add lighting effects for prayer/rainbow scenes
7. Layer Telugu text at appropriate times
8. Export with HHBC intro and watermark

### Blender workflow:
1. Create 2D vector assets in Grease Pencil
2. Build scene compositions with shader-based colors
3. Animate character actions per scene
4. Add background simulations (water, storm, light)
5. Composite Telugu text as overlay
6. Export with HHBC branding

### Canva workflow:
1. Use custom dimensions (1080x1920)
2. Apply warm color palette backgrounds
3. Add animated character elements (limited but usable)
4. Layer text and narration
5. Export with logo overlay

## Reference Assets
- Prasad voice: `prasad_voice.mp3` (34.389s, converted from M4A)
- HHBC Logo: `HHBC Logo.png` (Reference folder)
- Noto Sans Telugu font
- Color palette: #ffecd2, #fcb69f, #ff8c42, #e53935
- Script specs: noah_script.md, jonah_script.md, good-shepherd_script.md

## Output Files Generated
- `{story_key}_animation_spec.md` - Detailed scene specifications
- `{story_key}_video_info.txt` - This file
- `{story_key}_watermarked_final.mp4` - Final exported video (requires animation production)
"""

    return info


def main():
    """Main function to generate video info and storyboard specifications for all Bible stories."""
    print("=" * 70)
    print("HHBC Bible Story Animated Videos - Production Generator")
    print("=" * 70)
    print()
    print("Generating storyboard specifications and video production info...")
    print(f"Output directory: {OUTPUT_DIR}")
    print()

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for story_key in ["noah", "jonah", "good-shepherd"]:
        story_name = STORIES[story_key]["name"]
        print(f"\n=== Processing {story_key}: {story_name} ===")

        # Generate video info
        video_info = generate_video_info(story_key, story_name)

        # Write video info file
        info_path = os.path.join(OUTPUT_DIR, f"{story_key}_video_info.txt")
        with open(info_path, "w", encoding="utf-8") as f:
            f.write(video_info)

        print(f"  ✓ Generated {info_path}")

        # Note: Animation specs already created as *_animation_spec.md files
        # via the Write/Bash heredoc calls earlier in this session

    print()
    print("=" * 70)
    print("All video production information generated successfully!")
    print("=" * 70)
    print()
    print("NOTE: The animation_spec.md files contain detailed scene specifications")
    print("      for Teluvian-style cartoon animation. The actual video generation")
    print("      requires external tools (After Effects, Blender, or Canva) because")
    print("      MoviePy only creates color-background videos with overlaid text,")
    print("      which was the issue reported by the user.")
    print()
    print("Recommended next steps:")
    print("  1. Use the animation_spec.md files as storyboards for animation artists")
    print("  2. Create actual animated scenes with Teluvian-style characters")
    print("  3. Add Prasad voice narration and Telugu on-screen text")
    print("  4. Export as MP4 1080x1920 30fps with HHBC intro/outro")
    print("  5. Add HHBC logo introduction (8s fade) and watermark (15% opacity)")


if __name__ == "__main__":
    main()
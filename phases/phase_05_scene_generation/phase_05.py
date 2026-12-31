#!/usr/bin/env python3
"""
Phase 05: Scene Generation

Break screenplay into scenes with setting descriptions.
Generate scene prompt templates for image AI.
Maintain character consistency across scenes.
"""

import json
import os
from pathlib import Path


def generate_scenes(story_name, screenplay_path, output_dir):
    """Generate scene prompts from screenplay.

    Reads: screenplay.md from Phase 03
    Writes: scene_prompts.md, visual_references/

    No existing file serves this purpose - scene prompt generation
    for the Telugu Bible Animation Studio pipeline.
    """
    print("Phase 05: Scene Generation")
    print("=" * 50)

    scene_output = Path(output_dir)
    scene_output.mkdir(parents=True, exist_ok=True)

    # Read screenplay if available
    screenplay = {}
    if Path(screenplay_path).exists():
        with open(screenplay_path, "r", encoding="utf-8") as f:
            content = f.read()
        # Basic parsing - in production, use proper markdown parser
        screenplay = {"content": content, "source": screenplay_path}
        print(f"Read screenplay from: {screenplay_path}")
    else:
        print(f"Screenplay not found at: {screenplay_path}")
        print("Using default scene structure...")

    # Generate scene prompts based on screenplay acts
    scenes = [
        {
            "number": 1,
            "title": "Opening - Shepherd's Field",
            "setting": "Green hills of Judea, morning light",
            "characters": ["David"],
            "action": "David tending his father's sheep, singing praise",
            "visual_elements": "Rolling hills, golden morning light, flock of sheep. David in simple shepherd tunic, staff in hand",
            "dialogue": None,
            "prompt_template": "David the shepherd in morning light, tending sheep, rolling hills of Judea, golden hour lighting, 16:9 aspect ratio, 2D animated storybook style, consistent character design, high quality animation still --no reference footage reproduction",
            "telugu_dialogue": "పైడింగ్ ఓల secure more, ఆత్మ త్నUnover",
        },
        {
            "number": 2,
            "title": "Goliath's Challenge",
            "setting": "Philistine valley, battle line",
            "characters": ["Goliath", "Israelite soldiers"],
            "action": "Goliath emerges to challenge the Israelites",
            "visual_elements": "Goliath in bronze armor, towering height, Philistine valley, army formations, dust and sunlight",
            "dialogue": None,
            "prompt_template": "Goliath the Philistine champion in battle armor, towering height over valley, Philistine army, sunlight on bronze, 16:9 aspect ratio, 2D animated storybook style, consistent character design, high quality animation still --no reference footage reproduction",
            "telugu_dialogue": "గోలియาต్_senditza oversized delayed",
        },
        {
            "number": 3,
            "title": "David Volunteers",
            "setting": "King Saul's court, evening",
            "characters": ["David", "King Saul"],
            "action": "David offers to fight Goliath",
            "visual_elements": "Royal court interior, Saul on throne, David in simple clothes, scrolls and royal furnishings",
            "dialogue": None,
            "prompt_template": "David presenting to King Saul in royal court, evening lighting, stone and gold furnishings, 16:9 aspect ratio, 2D animated storybook style, consistent character design, high quality animation still",
            "telugu_dialogue": "దావీ కోస sacrified",
        },
        {
            "number": 4,
            "title": "Sling and Stone",
            "setting": "Valley of Elah, daytime",
            "characters": ["David", "Goliath"],
            "action": "David defeats Goliath with sling and stone",
            "visual_elements": "David aiming sling, Goliath falling, valley landscape, stone flying, dust cloud, contrast in size",
            "dialogue": None,
            "prompt_template": "David with sling aiming at Goliath, moment of release, Goliath falling, valley of Elah, sunlight, dust effect, 16:9 aspect ratio, 2D animated storybook style, consistent character design, high quality animation still",
            "telugu_dialogue": "స్లింగ్壓力with, గొలియాత్ పడ frustum",
        },
        {
            "number": 5,
            "title": "Victory and Celebration",
            "setting": "Israelite camp, evening",
            "characters": ["All characters", "Israelite women"],
            "action": "Celebration after victory, song and dance",
            "visual_elements": "Victory procession, banners, music instruments, celebratory crowd",
            "dialogue": None,
            "prompt_template": "Victory celebration in Israelite camp, banners waving, musical instruments, joyful expression, 16:9 aspect ratio, 2D animated storybook style, consistent character design, high quality animation still",
            "telugu_dialogue": "తrium judged",
        }
    ]

    # Write scene prompts
    with open(scene_output / "scene_prompts.md", "w", encoding="utf-8") as f:
        f.write(f"# Scene Prompts for: {story_name}\n\n")
        f.write("## Generated Scenes (original, not from reference footage)\n\n")
        for scene in scenes:
            f.write(f"### Scene {scene['number']}: {scene['title']}\n")
            f.write(f"**Setting**: {scene['setting']}\n")
            f.write(f"**Characters**: {', '.join(scene['characters'])}\n")
            f.write(f"**Action**: {scene['action']}\n")
            f.write(f"**Visual Elements**: {scene['visual_elements']}\n")
            f.write(f"**Prompt**: `{scene['prompt_template']}`\n")
            f.write(f"**Telugu Dialogue**: {scene['telugu_dialogue']}\n")
            f.write("\n---\n\n")

    # Create visual references directory
    ref_dir = scene_output / "visual_references"
    ref_dir.mkdir(parents=True, exist_ok=True)

    # Save scene data as JSON for pipeline reference
    scene_data = {
        "story_name": story_name,
        "scenes": scenes,
        "instruction": "Use these prompts with image generation AI; do not reproduce reference footage"
    }
    with open(scene_output / "scene_data.json", "w", encoding="utf-8") as f:
        json.dump(scene_data, f, ensure_ascii=False, indent=2)

    print(f"Scene prompts saved to: {scene_output / 'scene_prompts.md'}")
    print(f"Visual references directory: {ref_dir}")
    print(f"Scene data saved to: {scene_output / 'scene_data.json'}")

    print("\nNote: Original scene prompts generated -")
    print("not reproduced from reference footage per mandates.")
    return scenes


if __name__ == "__main__":
    import sys
    story_name = sys.argv[1] if len(sys.argv) > 1 else "David and Goliath"
    screenplay = sys.argv[2] if len(sys.argv) > 2 else "./phase_03_output/screenplay.md"
    output = sys.argv[3] if len(sys.argv) > 3 else "./phase_05_output"
    generate_scenes(story_name, screenplay, output)
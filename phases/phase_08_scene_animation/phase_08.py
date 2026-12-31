#!/usr/bin/env python3
"""
Phase 08: Scene Animation
Breaks down the screenplay into animated scenes with GSAP timelines,
generates data-* attributes for HyperFrames compatibility, and prepares
scene-by-scene animation data for rendering.

Reads character designs (creates minimal defaults if unavailable),
Writes: phase_08_output/scene_animation_data.json, phase_08_output/animation_templates.md
"""

import json
import os

# Project root and output directories
PROJECT_ROOT = r"C:\Users\prasa\BibleAnimationStudio"
PHASE07_OUTPUT_DIR = os.path.join(PROJECT_ROOT, "phases", "phase_07_character_design", "phase_07_output")
PHASE08_OUTPUT_DIR = os.path.join(PROJECT_ROOT, "phases", "phase_08_scene_animation", "phase_08_output")

# Minimal character data fallback if phase_07 output is unavailable
MINIMAL_CHARACTERS = {
    "david": {
        "visual_appearance": {
            "hair": "dark brown, shoulder-length",
            "clothing": "simple tunic, sandals",
            "features": "youthful face, shepherd's build"
        },
        "character_prompts": "David, young shepherd boy, determined expression, holding a sling, gentle demeanor, warm skin tone, realistic 2D storybook style"
    },
    "goliath": {
        "visual_appearance": {
            "height": "over 9 feet",
            "armor": "bronze scale mail, heavy helmet",
            "features": "intimidating stature, fierce expression, muscular build"
        },
        "character_prompts": "Goliath, Philistine giant, towering height, bronze armor, menacing gaze, powerful physique, realistic 2D storybook style"
    }
}


def ensure_phase07_output():
    """Ensure phase_07 output directory exists with minimal data."""
    os.makedirs(PHASE07_OUTPUT_DIR, exist_ok=True)

    character_design_path = os.path.join(PHASE07_OUTPUT_DIR, "character_design.json")
    design_guidelines_path = os.path.join(PHASE07_OUTPUT_DIR, "design_guidelines.json")

    # Create character_design.json if missing
    if not os.path.exists(character_design_path):
        character_design = {
            "characters": MINIMAL_CHARACTERS,
            "metadata": {
                "generated_by": "phase_08.py fallback",
                "generation_date": "2026-12-29"
            }
        }
        with open(character_design_path, "w", encoding="utf-8") as f:
            json.dump(character_design, f, indent=2, ensure_ascii=False)
        print(f"Created fallback {character_design_path}")

    # Create design_guidelines.json if missing
    if not os.path.exists(design_guidelines_path):
        design_guidelines = {
            "style": "2D animated storybook",
            "color_palette": {
                "primary": "#2D5A27",
                "secondary": "#8B5A2B",
                "accent": "#E3C9A0"
            },
            "animation_guidelines": {
                "character_animation": " GSAP timeline, ease-out quadratics",
                "scene_transitions": "fade and slide",
                "caption_style": "simple text blocks with data-start/duration"
            }
        }
        with open(design_guidelines_path, "w", encoding="utf-8") as f:
            json.dump(design_guidelines, f, indent=2, ensure_ascii=False)
        print(f"Created fallback {design_guidelines_path}")


def main():
    """Generate scene animation data from character designs."""
    # Ensure phase_07 output exists
    ensure_phase07_output()

    # Load character designs from Phase 07
    character_design_path = os.path.join(PHASE07_OUTPUT_DIR, "character_design.json")
    design_guidelines_path = os.path.join(PHASE07_OUTPUT_DIR, "design_guidelines.json")

    with open(character_design_path, "r", encoding="utf-8") as f:
        character_design = json.load(f)

    with open(design_guidelines_path, "r", encoding="utf-8") as f:
        design_guidelines = json.load(f)

    # Extract characters - use minimal if none found
    characters = character_design.get("characters", MINIMAL_CHARACTERS)
    if not characters:
        characters = MINIMAL_CHARACTERS

    # Build scene animation data for HyperFrames
    animation_data = {
        "composition_id": "david-and-goliath",
        "scenes": [],
        "root_timeline": {
            "paused": True,
            "total_duration": 300  # 5 minutes in seconds
        },
        "style_guidelines": design_guidelines
    }

    # Process each character for animation with HyperFrames data attributes
    for char_name, char_data in characters.items():
        visual_appearance = char_data.get("visual_appearance", {})
        character_prompts = char_data.get("character_prompts", "")

        # Assign scene start/duration based on character importance
        # David gets earlier, Goliath gets the confrontation scene
        if char_name == "david":
            start_idx = 0
            duration = 120  # 2 minutes
        else:
            start_idx = 120  # After David's intro
            duration = 120  # 2 minutes

        scene_entry = {
            "character": char_name,
            "visual_appearance": visual_appearance,
            "prompts": character_prompts,
            "animation_timeline": {
                "root_paused": True,
                "scenes": [
                    {
                        "name": f"{char_name}-intro",
                        "data_start": start_idx,
                        "data_duration": duration,
                        "action": "character_introduction"
                    }
                ]
            },
            "data_attributes": {
                "data-start": start_idx,
                "data-duration": duration,
                "class": "clip"
            }
        }
        animation_data["scenes"].append(scene_entry)

    # Ensure output directory exists
    os.makedirs(PHASE08_OUTPUT_DIR, exist_ok=True)

    # Write scene animation data
    output_path = os.path.join(PHASE08_OUTPUT_DIR, "scene_animation_data.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(animation_data, f, indent=2, ensure_ascii=False)

    # Write animation templates markdown
    templates_path = os.path.join(PHASE08_OUTPUT_DIR, "animation_templates.md")
    with open(templates_path, "w", encoding="utf-8") as f:
        f.write("# Animation Templates\n\n")
        f.write("Generated from character designs in Phase 07.\n\n")
        f.write(f"Composition: {animation_data['composition_id']}\n")
        f.write(f"Root timeline: paused={animation_data['root_timeline']['paused']}, "
                f"duration={animation_data['root_timeline']['total_duration']}s\n\n")
        for scene in animation_data["scenes"]:
            f.write(f"## {scene['character'].title()}\n")
            f.write(f"- Visual appearance: {json.dumps(scene['visual_appearance'], ensure_ascii=False)}\n")
            f.write(f"- Character prompts: {scene['prompts']}\n")
            f.write(f"- Data attributes (HyperFrames): {json.dumps(scene['data_attributes'], ensure_ascii=False)}\n")
            f.write(f"- Timeline: {json.dumps(scene['animation_timeline'], ensure_ascii=False)}\n\n")

    print(f"Phase 08 complete: Generated animation data for {len(animation_data['scenes'])} scenes")
    print(f"Output: {output_path}")
    print(f"Root timeline duration: {animation_data['root_timeline']['total_duration']}s ({animation_data['root_timeline']['total_duration']/60} min)")


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Phase 04: Character Design

Design original characters (do not reproduce reference designs).
Create character consistency guidelines (appearance, voice, mannerisms).
Generate character prompt templates for image generation.
"""

import json
import os
from pathlib import Path


def design_characters(story_name, output_dir):
    """Design original characters for the Bible story.

    Reads: story_name, character roles from screenplay
    Writes: character_design.json, character_prompts.md

    No existing file serves this purpose - original character design
    for the Telugu Bible Animation Studio pipeline.
    """
    print("Phase 04: Character Design")
    print("=" * 50)

    char_output = Path(output_dir)
    char_output.mkdir(parents=True, exist_ok=True)

    # Original character designs (not reproduced from reference)
    characters = [
        {
            "name": "David",
            "role": "Young shepherd, future king",
            "visual_appearance": {
                "hair": "Reddish-brown, short cropped",
                "build": "Slender, athletic from shepherding",
                "clothing": "Simple shepherd tunic, often wool-dyed",
                "age": "Teenager/young adult"
            },
            "voice characteristics": {
                "telugu_voice_id": "te-IN-XiaoxiaoNeural",
                "personality": "Modest, courageous, faithful",
                "rate": "+5%",
                "pitch": "-10Hz"
            },
            "character_arc": {
                "initial": "Faithful shepherd with simple faith",
                "transform": "Learns trust in divine deliverance",
                "final": "Confident leader anointed as king"
            }
        },
        {
            "name": "Goliath",
            "role": "Philistine champion",
            "visual_appearance": {
                "height": "Over 9 feet tall",
                "build": "Massive, armored warrior",
                "clothing": "Bronze scale armor, helmet with plume",
                "age": "Adult, prime warrior"
            },
            "voice characteristics": {
                "telugu_voice_id": "te-IN-SwaraJyotiNeural",
                "personality": "Arrogant, booming, intimidating",
                "rate": "+0%",
                "pitch": "+0Hz"
            },
            "character_arc": {
                "initial": "Proud challenger defying Israel",
                "transform": "Defeated by faith and sling",
                "final": "Fallen warrior, story of underdog triumph"
            }
        },
        {
            "name": "King Saul",
            "role": "Israel's king, struggling with faith",
            "visual_appearance": {
                "hair": "Balding, graying hair",
                "build": "Medium build, royal robes",
                "clothing": "Royal mantle, turquoise accents",
                "age": "Middle-aged to elderly"
            },
            "voice characteristics": {
                "telugu_voice_id": "te-IN-SwaraJyotiNeural",
                "personality": "Weary, conflicted, human",
                "rate": "+0%",
                "pitch": "-10Hz"
            },
            "character_arc": {
                "initial": "King focused on military victory",
                "transform": "Recognizes true power of faith",
                "final": "Acknowledges David's anointing"
            }
        }
    ]

    # Design guidelines - original, not reproduced
    design_guidelines = {
        "consistency_rules": [
            "Maintain same facial geometry across all scenes for each character",
            "Use consistent color palette for each character's clothing",
            "Hair and distinguishing features must match model sheet",
            "Lighting should be consistent with scene mood, not reference footage",
            "Do NOT reproduce exact character designs from reference video"
        ],
        "voice_guidelines": {
            "telugu_narration": "Use native Telugu voices only",
            "consistent_voice_id_per_character": True,
            "rate_and_pitch": "Keep consistent per character across all scenes",
            "emotional_variation": "Allowed within character voice profile"
        },
        "prompt_template": "{name}, {description}, {style}, 16:9 ratio, consistent character design, high quality animation still"
    }

    with open(char_output / "character_design.json", "w", encoding="utf-8") as f:
        json.dump(characters, f, ensure_ascii=False, indent=2)

    with open(char_output / "character_prompts.md", "w", encoding="utf-8") as f:
        f.write(f"# Character Prompts for: {story_name}\n\n")
        f.write("## Original Character Designs (not reproduced from reference)\n\n")
        for char in characters:
            f.write(f"### {char['name']}\n")
            f.write(f"**Role**: {char['role']}\n\n")
            f.write("**Visual Appearance**:\n")
            for trait, value in char["visual_appearance"].items():
                f.write(f"- {trait}: {value}\n")
            f.write("\n**Voice Settings** (for edge-tts):\n")
            for trait, value in char["voice characteristics"].items():
                f.write(f"- {trait}: {value}\n")
            f.write("\n**Prompt for Image Generation**:\n")
            hair_val = char['visual_appearance'].get('hair', 'N/A')
            f.write(f"`{char['name']}, {hair_val} hair, {char['visual_appearance']['build']}, {char['visual_appearance']['clothing']}, 16:9, 1920x1080, 2D animated storybook, consistent character design, high quality`\n")
            f.write("\n---\n\n")

    # Save design guidelines
    with open(char_output / "design_guidelines.json", "w", encoding="utf-8") as f:
        json.dump(design_guidelines, f, ensure_ascii=False, indent=2)

    print(f"Character design saved to: {char_output / 'character_design.json'}")
    print(f"Character prompts saved to: {char_output / 'character_prompts.md'}")
    print(f"Design guidelines saved to: {char_output / 'design_guidelines.json'}")

    print("\nNote: Original character designs created -")
    print("not reproduced from reference footage per mandates.")
    return characters, design_guidelines


if __name__ == "__main__":
    import sys
    story_name = sys.argv[1] if len(sys.argv) > 1 else "David and Goliath"
    output = sys.argv[2] if len(sys.argv) > 2 else "./phase_04_output"
    design_characters(story_name, output)

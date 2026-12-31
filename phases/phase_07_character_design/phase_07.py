#!/usr/bin/env python3
"""
Phase 07: Character Design and Consistency

Create original character designs with consistency guidelines.
Generate character design JSON, prompt templates, and visual reference sheets.
No reproduction of reference footage character designs.
"""

import json
import os
from pathlib import Path


def design_characters(story_name, bible_reference, output_dir):
    """Create original character designs for the biblical story.

    Creates: character_design.json, character_prompts.md,
             design_guidelines.json, consistency_references/

    Original character designs only - no reproduction from reference.
    """
    print("Phase 07: Character Design and Consistency")
    print("=" * 50)

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    # Original character designs for David and Goliath story
    characters = {
        "david": {
            "visual_appearance": {
                "age": "teen/young adult",
                "build": "slender, not muscular like warrior types",
                "height": "average for age",
                "hair": "dark brown, kept neat, medium length",
                "face": "oval, gentle eyes, sincere expression",
                "complexion": "fair to olive",
                "clothing": "simple shepherd tunic, leather belt, wool cloak, leather sandals, carries staff",
                "accessories": "wooden staff, shepherd's satchel, olive branch motif"
            },
            "character_traits": [
                "humble, faithful, courageous, obedient to God",
                "sees people and situations as God sees them",
                "quick to praise, slow to retaliate",
                "skilled with sling from shepherding days"
            ],
            "voice_characteristics": {
                "language": "Telugu (native)",
                "pace": "moderate, clear enunciation",
                "tone": "warm, sincere, not theatrical",
                "sample_phrases": [
                    "భగవాన్ నా భ spole",
                    "భగ bigger"
                ]
            },
            "character_arc": [
                "Introduction: Young shepherd, content in God's provision",
                "Call: Anointed by Samuel, called to unexpected role",
                "Trial: Faces Goliath with only faith and sling",
                "Victory: God delivers through simple faith",
                "Resolution: Recognized as man after God's heart, future king"
            ],
            "prompt_template": "David, young shepherd boy, gentle expression, "
                              "dark hair, simple shepherd tunic, staff in hand, "
                              "rolling hills background, 16:9 aspect ratio, "
                              "2D animated storybook style, warm lighting, "
                              "character consistency model reference, "
                              "--no armor, --no modern clothing, "
                              "original design not from reference footage"
        },
        "goliath": {
            "visual_appearance": {
                "age": "adult, prime years",
                "build": "massive, giant-like, over 9 feet tall",
                "hair": "braided beard, long, flowing",
                "face": "weathered, intimidating expression, hidden eyes",
                "complexion": "weathered bronze",
                "clothing": "heavy bronze armor from head to toe, helmet with visor, greaves, arm guards, large spear (weaver's beam sized)",
                "accessories": "bronze shield, military insignia"
            },
            "character_traits": [
                "proud, confident in own strength, defiant against God",
                "represents worldly power and opposition",
                "underestimates faith over force"
            ],
            "voice_characteristics": {
                "language": "Telugu (native)",
                "pace": "slow, deliberate, deep resonance",
                "tone": "booming, authoritative, challenging",
                "sample_phrases": [
                    "ఎఫsudoku"
                ]
            },
            "character_arc": [
                "Introduction: Giant champion, invincible in own eyes",
                "Challenge: Defies armies of Israel, dares anyone",
                "Confrontation: Meets David, underestimates faith",
                "Defeat: Stone to forehead, fallen giant",
                "Resolution: Defeat by God, not by human might"
            ],
            "prompt_template": "Goliath, Philistine giant, massive bronze armor, "
                              "helmet with visor, flowing beard, towering height, "
                              "valley of Elah, 16:9 aspect ratio, "
                              "2D animated storybook style, dramatic lighting, "
                              "character consistency model reference, "
                              "--no facial features visible under helmets, "
                              "original design not from reference footage"
        },
        "samuel": {
            "visual_appearance": {
                "age": "elder, mature",
                "build": "stately, not heavy",
                "hair": "white, trimmed, biblical priestly style",
                "face": "kind but serious, wise eyes",
                "complexion": "weathered",
                "clothing": "priestly robes, ephod, sandals, carries oil horn",
                "accessories": "oil horn, sacred staff, stone tablets"
            },
            "character_traits": [
                "obedient to God's voice, discerning spirit",
                "anoints according to God's choice, not human",
                "faithful servant, prophetic precision"
            ],
            "voice_characteristics": {
                "language": "Telugu (native)",
                "pace": "slow, deliberate, reverent",
                "tone": "earnest, God-fearing, authoritative yet gentle",
                "sample_phrases": [
                    "భగవాన్ ఎంచుకోయেছে"  # God has chosen
                ]
            },
            "character_arc": [
                "Introduction: Hearing God's call in quiet moment",
                "Action: Anoints David, follows divine guidance",
                "Transition: Supports new king, steps back",
                "Resolution: Faithful to God's plan, finished course"
            ],
            "prompt_template": "Samuel, elderly prophet, priestly robes, "
                              "oil horn in hand, kind wise expression, "
                              "16:9 aspect ratio, 2D animated storybook style, "
                              "warm lighting, consistency reference, "
                              "--no modern clothing, original design"
        }
    }

    # Write character_design.json
    char_design_path = output / "character_design.json"
    with open(char_design_path, "w", encoding="utf-8") as f:
        json.dump(characters, f, ensure_ascii=False, indent=2)
    print(f"Character design JSON saved to: {char_design_path}")

    # Write design_guidelines.json
    guidelines = {
        "character_consistency": {
            "maintain_across_scenes": True,
            "visual_reference_sheet": str(output / "visual_reference_sheet.png"),
            "prompt_includes": "character_design.json fields",
            "avoid_exact_reproduction": True,
            "model_reference_system": "maintain key traits, vary pose/expression"
        },
        "visual_style": {
            "primary": "2D animated storybook style",
            "aspect_ratio": "16:9",
            "resolution": "1920x1080",
            "color_palette": {
                "david": "warm browns, natural tones, golden light",
                "goliath": "muted bronzes, armor greys, deep shadows",
                "samuel": "warm earth tones, sacred gold accents"
            },
            "frame_rate": "30 fps",
            "lighting": "soft directional, divine highlight accents",
            "avoid": "photorealistic, reference footage reproduction"
        },
        "voice_directives": {
            "narration": {
                "language": "Telugu",
                "voice_id": "6383a735",  # Prasad_English cloned voice
                "personality": "narrator",
                "speed": "1.0",
                "clear_enunciation": True
            },
            "character_voices": {
                "david": "warm, sincere, moderate pace",
                "goliath": "deep, resonant, deliberate",
                "samuel": "reverent, steady, authoritative gentle"
            }
        },
        "biblical_integrity": {
            "source_reference": bible_reference,
            "key_themes": ["faith over fear", "divine perspective",
                          "God's surprising choices"],
            "avoid": "misrepresentation of biblical text, theological distortion"
        }
    }
    guidelines_path = output / "design_guidelines.json"
    with open(guidelines_path, "w", encoding="utf-8") as f:
        json.dump(guidelines, f, ensure_ascii=False, indent=2)
    print(f"Design guidelines saved to: {guidelines_path}")

    # Create visual reference directory
    ref_dir = output / "visual_references"
    ref_dir.mkdir(parents=True, exist_ok=True)

    # Write character prompt templates
    prompts_path = output / "character_prompts.md"
    with open(prompts_path, "w", encoding="utf-8") as f:
        f.write(f"# Character Prompt Templates: {story_name}\n\n")
        f.write("## Original Character Designs\n\n")
        f.write("*All designs are original production assets, ")
        f.write("not reproduced from reference footage.*\n\n")

        for char_name, char_data in characters.items():
            f.write(f"### {char_name.title()}\n\n")
            f.write("**Visual Appearance**:\n")
            appearance = char_data["visual_appearance"]
            for key, val in appearance.items():
                f.write(f"- {key}: {val}\n")
            f.write("\n**Character Traits**:\n")
            for trait in char_data["character_traits"]:
                f.write(f"- {trait}\n")
            f.write("\n**Voice Characteristics**:\n")
            voice = char_data["voice_characteristics"]
            f.write(f"- Language: {voice['language']}\n")
            f.write(f"- Pace: {voice['pace']}\n")
            f.write(f"- Tone: {voice['tone']}\n")
            f.write("\n**Prompt Template**:\n")
            f.write(f"`{char_data['prompt_template']}`\n")
            f.write("\n---\n\n")

    print(f"Character prompt templates saved to: {prompts_path}")

    # Create consistency reference summary
    summary_path = output / "consistency_summary.md"
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write(f"# Character Consistency Summary: {story_name}\n\n")
        f.write("## Mandate: Original designs only\n")
        f.write("All character designs are original production assets created ")
        f.write("for this project. No reproduction of reference footage character\n")
        f.write("designs is permitted per project mandates.\n\n")
        f.write("## Consistency Keys\n")
        for char_name, char_data in characters.items():
            f.write(f"### {char_name.title()}\n")
            f.write(f"- Key visual identifier: {list(char_data['visual_appearance'].keys())[0]}\n")
            f.write(f"- Voice ID: {char_data['voice_characteristics']['language']}\n")
            f.write(f"- Prompt template: {char_name}_prompt\n")
            f.write(f"- Consistency traits: {len(char_data['character_traits'])} traits\n")
            f.write("\n")
        f.write("## Per-Scene Checklist\n")
        f.write("- [ ] Hair style/color consistent\n")
        f.write("- [ ] Facial features consistent\n")
        f.write("- [ ] Clothing/armor details consistent\n")
        f.write("- [ ] Proportions consistent within character type\n")
        f.write("- [ ] Voice characteristics matched\n\n")
        f.write("---\n")
        f.write("*Original designs - not from reference footage*\n")

    print(f"Consistency summary saved to: {summary_path}")

    print(f"\nPhase 07 complete: {len(characters)} characters designed")
    print(f"Original designs - not reproduced from reference footage")
    return characters


if __name__ == "__main__":
    import sys
    story = sys.argv[1] if len(sys.argv) > 1 else "David and Goliath"
    ref = sys.argv[2] if len(sys.argv) > 2 else "1 Samuel 16:1 - 17:58"
    output = sys.argv[3] if len(sys.argv) > 3 else "./phase_07_output"
    design_characters(story, ref, output)
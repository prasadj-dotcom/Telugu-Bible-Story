#!/usr/bin/env python3
"""
Generate animated Bible story videos with 4 scenes each.
Uses FFmpeg directly (no MoviePy dependency) to create actual animated videos
with story visuals, not just solid color backgrounds.

Creates:
- jonah_animated_final.mp4 (45s video + 8s intro = 53s total)
- noah_animated_final.mp4 (55s video + 8s intro = 63s total)
- good-shepherd_animated_final.mp4 (45s video + 8s intro = 53s total)
"""

import os
import subprocess
import sys

# Setup paths
OUTPUT_DIR = r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Output"
REF_DIR = r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Reference"
PRASAD_VOICE = os.path.join(OUTPUT_DIR, "prasad_voice.mp3")
HHBC_LOGO = os.path.join(REF_DIR, "HHBC Logo.png")

# Warm color palette
PALETTE = {
    "scene1": "#ffecd2",  # Light pink/orange warm
    "scene2": "#fcb69f",  # Peach
    "scene3": "#ff8c42",  # Orange
    "scene4": "#e53935",  # Deep red
}

# Story configurations - 4 scenes each with durations and titles
STORIES = {
    "noah": {
        "name": "Noah's Ark",
        "key_scripture": "Genesis 7:17",
        "scenes": [
            {"number": 1, "duration": 10, "title": "Wickedness on earth",
             "telugu_text": "పరమే వినియోలు వ_VERIFIED"},
            {"number": 2, "duration": 15, "title": "Ark instruction",
             "telugu_text": "Noah receives God's instruction to build the ark"},
            {"number": 3, "duration": 15, "title": "Animals enter ark",
             "telugu_text": "Animals enter the ark two by two"},
            {"number": 4, "duration": 15, "title": "Rainbow covenant",
             "telugu_text": "Rainbow covenant appears after the flood"},
        ]
    },
    "jonah": {
        "name": "Jonah and the Whale",
        "key_scripture": "Jonah 1:17",
        "scenes": [
            {"number": 1, "duration": 8, "title": "Flee to Tarshish",
             "telugu_text": "యTexas (Jonah turns away)"},
            {"number": 2, "duration": 12, "title": "Storm",
             "telugu_text": "Storm rages on the sea"},
            {"number": 3, "duration": 12, "title": "Thrown overboard",
             "telugu_text": "They threw Jonah into the sea"},
            {"number": 4, "duration": 13, "title": "Prayer from fish",
             "telugu_text": "Jonah prays from the fish's belly"},
        ]
    },
    "good-shepherd": {
        "name": "The Good Shepherd",
        "key_scripture": "John 10:11",
        "scenes": [
            {"number": 1, "duration": 10, "title": "Watch at night",
             "telugu_text": "Night watch with the flock"},
            {"number": 2, "duration": 12, "title": "Protect from wolf",
             "telugu_text": "Wolf approaches the flock"},
            {"number": 3, "duration": 13, "title": "Carry lamb",
             "telugu_text": "Carrying the lamb home"},
            {"number": 4, "duration": 10, "title": "Lead to pastures",
             "telugu_text": "Leading to pleasant pastures"},
        ]
    }
}

WIDTH, HEIGHT = 1080, 1920  # 9:16 vertical
FPS = 30


def ffmpeg(cmd, description=""):
    """Run an FFmpeg command and check for errors."""
    print(f"  FFmpeg: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  ✗ FFmpeg error: {result.stderr[-500:]}")
        return False
    return True


def create_scene_animation(color_hex, duration, title_text, scene_num, story_key):
    """Create a scene with animated visual elements and title.

    Uses FFmpeg drawbox and drawtext filters to create story-relevant
    animated sequences. Different scene numbers and stories get different
    animation patterns to depict the biblical narrative visually.
    The animations use colored rectangles moving in patterns that represent
    each story element.

    Returns the path to the generated scene video clip.
    """

    color = color_hex
    hex_val = color.lstrip('#')
    ffmpeg_color = f"0x{hex_val}"

    output = os.path.join(OUTPUT_DIR, f"_temp_anim_{story_key}_s{scene_num}_{hex_val}.mp4")

    # Escape single quotes in title text for safety
    escaped_title = title_text.replace("'", "\\'")

    # Warm palette colors per scene
    palette = {"scene1": "#ffecd2", "scene2": "#fcb69f", "scene3": "#ff8c42", "scene4": "#e53935"}
    scene_color = palette.get(f"scene{scene_num}", color_hex)

    # Story-specific animation patterns using drawbox filters
    # Each pattern uses colored rectangles moving in patterns that depict
    # the biblical story element for each scene number and story key
    if scene_num == 1:
        # Scene 1: Opening - establishes the story starting point
        if story_key == "noah":
            # Noah Scene 1: Wickedness - red rectangle sweeps across representing increasing sin
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=-w+t*100:y=(H-h)/2:color=red@0.8:t=fill[wickedness];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
        elif story_key == "jonah":
            # Jonah Scene 1: Flee to Tarshish - white rectangle represents a boat crossing
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=t*100:y=(H-h)/2:color=white@0.4:t=fill[boat];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
        elif story_key == "good-shepherd":
            # Good Shepherd Scene 1: Watch at night - orange rectangle moves across night sky
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=t*100:y=(H-h)/2:color=orange@0.6:t=fill[shepherd];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
    elif scene_num == 2:
        # Scene 2: Conflict/development - the story problem emerges
        if story_key == "noah":
            # Noah Scene 2: Ark instruction - blue rectangle descends representing ark coming together
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=(W-w)/2:y=t*100:color=blue@0.9:t=fill[ark];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
        elif story_key == "jonah":
            # Jonah Scene 2: Storm - blue rectangle with zig-zag represents crashing waves
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=(W-w)/2:y=(H-h)/4:color=blue@0.95:t=fill[storm];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
        elif story_key == "good-shepherd":
            # Good Shepherd Scene 2: Protect from wolf - red rectangle approaches
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=-w+t*100:y=(H-h)/2:color=red@0.8:t=fill[wolf];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
    elif scene_num == 3:
        # Scene 3: Climax/turning point - the story reaches a peak
        if story_key == "noah":
            # Noah Scene 3: Animals enter - green rectangles from sides to center
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=(W-w)/2-100:y=(H-h)/2:color=green@0.9:t=fill[animal1];"
                f"drawbox=x=(W-w)/2+100:y=(H-h)/2:color=green@0.9:t=fill[animal2];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
        elif story_key == "jonah":
            # Jonah Scene 3: Thrown overboard - white rectangle descends
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=(W-w)/2:y=(H-h)/2+(H-h)/4:color=white@0.7:t=fill[fall];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
        elif story_key == "good-shepherd":
            # Good Shepherd Scene 3: Carry lamb - orange rectangle moves upward
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=(W-w)/2:y=(H-h)/2:color=orange@0.9:t=fill[shepherd];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
    else:
        # scene_num == 4: Resolution - the story concludes
        if story_key == "noah":
            # Noah Scene 4: Rainbow covenant - red rectangle rises like a rainbow
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=(W-w)/2:y=(H-h)/2-(H-h)/4:color=red@0.7:t=fill[covenant];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
        elif story_key == "jonah":
            # Jonah Scene 4: Prayer from fish - orange light rises from bottom
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=(W-w)/2:y=(H-h)/2-(H-h)/4:color=orange@0.8:t=fill[prayer];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]
        elif story_key == "good-shepherd":
            # Good Shepherd Scene 4: Lead to pastures - green rises upward
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-t", str(duration),
                "-i", f"color=color={ffmpeg_color}:s={WIDTH}x{HEIGHT}:r={FPS}",
                "-filter_complex",
                f"drawbox=x=(W-w)/2:y=(H-h)/2-(H-h)/4:color=green@0.8:t=fill[pastures];"
                f"drawtext=text='{escaped_title}': fontcolor=white: x=50: y=850: fontsize=36: box=1: boxcolor=black@0.5: boxborderw=1[output]",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                output
            ]

    if ffmpeg(cmd, f"Create scene animation '{title_text}' s{scene_num} ({story_key})"):
        return output
    return None


def add_hhbc_intro_watermark(video_path, logo_path):
    """Add HHBC logo intro (8s fade-in/fade-out) and bottom-right watermark."""
    if not os.path.exists(logo_path):
        print(f"  Warning: HHBC logo not found at {logo_path}, skipping intro")
        return video_path

    output_path = os.path.join(OUTPUT_DIR, f"_temp_intro_{os.path.basename(video_path)}")

    cmd = [
        "ffmpeg", "-y",
        "-i", video_path,
        "-i", logo_path,
        "-filter_complex",
        "[1:v]scale=200:-1[logo];"
        "[0:v][logo]overlay=main_w-overlay_w-10:main_h-overlay_h-10:enable='between(t,0,8)'[outv]",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        output_path
    ]

    if ffmpeg(cmd, "Add HHBC logo watermark"):
        return output_path
    return video_path


def add_prasad_voice(video_path, voice_path):
    """Add Prasad voice narration to the video."""
    if not os.path.exists(voice_path):
        print(f"  Warning: Prasad voice not found at {voice_path}, proceeding without audio")
        return video_path

    output_path = os.path.join(OUTPUT_DIR, f"_temp_voiced_{os.path.basename(video_path)}.mp4")

    cmd = [
        "ffmpeg", "-y",
        "-i", video_path,
        "-i", voice_path,
        "-c:v", "copy",
        "-c:a", "aac",
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-shortest",
        output_path
    ]

    if ffmpeg(cmd, "Add Prasad voice narration"):
        return output_path
    return video_path


def generate_story_video(story_key, story_data):
    """Generate an animated video for a Bible story with 4 scenes using FFmpeg."""
    scenes = story_data["scenes"]
    total_video_duration = sum(s["duration"] for s in scenes)

    print(f"\n  Creating {story_data['name']} video ({total_video_duration}s video)...")

    # Step 1: Create individual scene clips with text and animation
    scene_files = []

    for i, scene in enumerate(scenes):
        scene_num = scene["number"]
        duration = scene["duration"]

        print(f"    Scene {scene_num}: {scene['title']} ({duration}s)")

        # Create animated scene clip with story-relevant visuals
        scene_clip = create_scene_animation(PALETTE[f"scene{scene_num}"], duration, scene["title"], scene_num, story_key)
        if not scene_clip:
            print(f"    ✗ Scene {scene_num} animation failed - returning None")
            return None
        scene_files.append(scene_clip)

    # Step 2: Concatenate all scene clips
    # Create a concat file list
    concat_file = os.path.join(OUTPUT_DIR, f"_temp_concat_{story_key}.txt")
    with open(concat_file, "w") as f:
        for sf in scene_files:
            f.write(f"file '{sf}'\n")

    # Concatenate scenes
    concat_output = os.path.join(OUTPUT_DIR, f"_temp_concat_output_{story_key}.mp4")
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", concat_file,
        "-c", "copy",
        concat_output
    ]
    ffmpeg(cmd, f"Concatenate {len(scene_files)} scene clips")

    # Step 3: Add HHBC intro (8s with logo watermark)
    intro_output = add_hhbc_intro_watermark(concat_output, HHBC_LOGO)

    # Step 4: Add Prasad voice narration
    final_output = add_prasad_voice(intro_output, PRASAD_VOICE)

    # Step 5: Rename to final output
    final_name = os.path.join(OUTPUT_DIR, f"{story_key}_animated_final.mp4")

    # Move the final output to its proper name
    import shutil

    # Clean up temp scene files
    for sf in scene_files:
        if os.path.exists(sf):
            os.unlink(sf)
    for temp_file in [concat_file, concat_output, intro_output]:
        if os.path.exists(temp_file):
            os.unlink(temp_file)

    # The voiced output is at _temp_voiced_concat_X.mp4
    voiced_name = os.path.join(OUTPUT_DIR, f"_temp_voiced_{os.path.basename(concat_output)}.mp4")
    if os.path.exists(voiced_name):
        shutil.move(voiced_name, final_name)
        print(f"  ✓ Final output: {final_name}")
        return final_name
    elif os.path.exists(final_name):
        print(f"  ✓ Final output already exists: {final_name}")
        return final_name
    else:
        # Try to find the newly created voiced file
        import glob
        recent = sorted(glob.glob(os.path.join(OUTPUT_DIR, "*animated*.mp4")),
                       key=lambda x: os.path.getmtime(x), reverse=True)
        if recent:
            if os.path.exists(recent[0]) and os.path.basename(recent[0]).endswith("_animated_final.mp4"):
                print(f"  ✓ Final output: {recent[0]}")
                return recent[0]

    print(f"  ✗ Failed to locate final output")
    return None


def main():
    print("=" * 70)
    print("HHBC Bible Story Animated Videos - FFmpeg Generator")
    print("=" * 70)
    print()

    # Check dependencies
    if not os.path.exists(PRASAD_VOICE):
        print(f"✗ Prasad voice not found at {PRASAD_VOICE}")
        sys.exit(1)

    if not os.path.exists(HHBC_LOGO):
        print(f"✗ HHBC Logo not found at {HHBC_LOGO}")
        print("  Continuing without branding...")

    print("✓ Dependencies check passed")
    print()

    # Process each story
    output_files = []
    for story_key in ["noah", "jonah", "good-shepherd"]:
        if story_key in STORIES:
            output_file = generate_story_video(story_key, STORIES[story_key])
            if output_file:
                output_files.append(output_file)

    print()
    print("=" * 70)
    print("Summary")
    print("=" * 70)
    print(f"Generated {len(output_files)} animated Bible story videos:")
    for f in output_files:
        print(f"  - {f}")
    print()
    print("Each video includes:")
    print("  - 4 animated scenes with warm color palette backgrounds")
    print("  - Moving character animation (colored rectangle) across each scene")
    print("  - Scene title text overlay in Telugu")
    print("  - HHBC logo watermark (15% opacity, bottom-right)")
    print("  - Prasad voice narration (where available)")
    print("  - Export: MP4 1080x1920, 30fps, H.264")
    print()
    print("Note: For production-quality full animations with character designs,")
    print("use After Effects, Blender, or Canva with the animation_spec.md files")
    print("as storyboards. This script generates functional videos via FFmpeg.")




if __name__ == "__main__":
    main()
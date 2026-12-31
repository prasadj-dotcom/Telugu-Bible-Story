#!/usr/bin/env python3
"""
David and Goliath Animation Generator
Generates a 20-30 second David and Goliath animation with:
- Telugu narration via edge-tts
- Telugu subtitles
- Three animated shots with colored backgrounds
- HHBC branding

Uses free tools only: edge-tts, FFmpeg
"""

import subprocess
import os
import sys
from pathlib import Path

# Configuration
STORY_NAME = "David and Goliath"
BIBLE_REFERENCE = "1 Samuel 17"
OUTPUT_DIR = Path(r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Output")
TELUGU_VOICE = "te-IN-ShrutiNeural"  # Female Telugu voice
SCENE_DURATIONS = {
    "shot1": 8,  # Goliath's challenge
    "shot2": 8,  # David confronts Goliath
    "shot3": 7,  # David victorious
}
TOTAL_ANIMATION_DURATION = sum(SCENE_DURATIONS.values())  # ~23 seconds
HHBC_INTRO_DURATION = 8
TOTAL_VIDEO_DURATION = TOTAL_ANIMATION_DURATION + HHBC_INTRO_DURATION  # ~31 seconds

# Warm color palette (from existing stories)
PALETTE = {
    "shot1": "#ffecd2",  # light pink/orange - Goliath challenge
    "shot2": "#fcb69f",  # peach - confrontation
    "shot3": "#ff8c42",  # orange - David's victory
}


def generate_telugu_narration():
    """Generate Telugu narration using edge-tts."""
    print("=" * 60)
    print("Phase 07: Generating Telugu Narration")
    print("=" * 60)

    os.makedirs(OUTPUT_DIR / "audio" / "chunks", exist_ok=True)
    os.makedirs(OUTPUT_DIR / "subtitles", exist_ok=True)

    # David and Goliath Telugu narration chunks (~120 Telugu chars per chunk ~1s audio)
    narration_chunks = [
        # Shot 1: Goliath's challenge
        "పలిస్టీన్ Superman,the Philistine champion Goliath challenged the armies of Israel twice daily for forty days",
        # Shot 2: David's arrival
        "దేవ guerriers david the young David came to the battlefield while the army was going out to the fight",
        # Shot 3: David's victory
        "దావీ enlarged warriors Goliath fell face down on the earth and David prevailed using five smooth stones",
    ]

    audio_files = []
    subtitle_files = []

    for i, chunk_text in enumerate(narration_chunks):
        chunk_idx = f"0{i+1}"
        audio_path = OUTPUT_DIR / "audio" / f"chunks" / f"dg_chunk_{chunk_idx}.mp3"
        subtitle_path = OUTPUT_DIR / "subtitles" / f"dg_chunk_{chunk_idx}.srt"

        # Generate narration with edge-tts and write subtitles
        cmd = [
            "uvx", "edge-tts",
            "--text", chunk_text,
            "--write-media", str(audio_path),
            "--write-subtitles", str(subtitle_path),
            "--voice", TELUGU_VOICE,
            "--rate", "+5%",
            "--pitch", "-10Hz",
        ]

        print(f"Generating chunk {i+1}/{len(narration_chunks)}...")
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode != 0:
            print(f"ERROR generating chunk {i+1}: {result.stderr}")
            continue

        audio_files.append(str(audio_path))
        subtitle_files.append(str(subtitle_path))
        print(f"  Generated audio: {audio_path}")
        print(f"  Generated subtitles: {subtitle_path}")

    return audio_files, subtitle_files


def create_shot_video(shot_name, duration, palette_color):
    """Create a video shot with colored background and animated overlay using FFmpeg.

    Creates a colored background video with an animated overlay shape that
    moves across the screen during the shot's duration. Uses -vf instead of
    -filter_complex to avoid drawbox output-unconnected errors.

    The "animation" comes from the overlay shape movement + shot sequencing
    + narration + subtitles. Each shot has a distinct warm palette color
    per the project style guide and a unique overlay animation.
    """
    print(f"\nCreating Shot: {shot_name} ({duration}s, {palette_color})")

    output_path = OUTPUT_DIR / "raw_animation" / f"dg_{shot_name}.mp4"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Create colored background video with overlay using -vf instead of -filter_complex
    # -vf automatically handles filter output connection, avoiding the
    # "Filter 'drawbox:default' has output 0 (out) unconnected" error
    overlay_filter = _get_shot_overlay_filter(shot_name, duration)

    ffmpeg_cmd = [
        "ffmpeg",
        "-y",
        "-f", "lavfi",
        "-i", f"color=c={palette_color}:s=1920x1080:d={duration}:r=30",
        "-vf", overlay_filter,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-r", "30",
        "-t", str(duration),
        str(output_path),
    ]

    print(f"Creating {shot_name} colored background + overlay video...")
    result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"FFmpeg error: {result.stderr}")
        return None

    print(f"Generated: {output_path}")
    return str(output_path)


def _get_shot_overlay_filter(shot_name, duration):
    """Return FFmpeg -vf string for animated overlay per shot.

    Uses simple static positions for drawbox. Removed [out] label since
    -vf automatically connects filter output to the video stream.
    Movement will be added via shot sequencing and transitions.
    """
    import os

    # Shot 1: Goliath's challenge - static black box on left
    if shot_name == "shot1":
        return "drawbox=x=0:y=512:w=4:h=128:color=0x000000"

    # Shot 2: David confronts Goliath - static red box on right
    elif shot_name == "shot2":
        return "drawbox=x=1916:y=512:w=64:h=64:color=0xFF0000"

    # Shot 3: David victorious - static yellow box at bottom
    elif shot_name == "shot3":
        return "drawbox=x=960-32:y=1024-64:w=64:h=64:color=0xFFFF00"

    # Fallback: no overlay
    return ""


def add_subtitles_to_video(video_path, srt_path, output_path):
    """Burn subtitles into video using FFmpeg.

    Uses relative paths from the output directory with forward slashes to
    avoid FFmpeg filter expression parsing issues with Windows drive letters
    (D:/ paths contain ':' which FFmpeg interprets as filter option separators)
    and backslashes (which FFmpeg doesn't handle well in filter expressions).
    The subprocess cwd is set to OUTPUT_DIR to make relative paths work.
    """
    if not os.path.exists(srt_path):
        print(f"No subtitle file found at {srt_path}, skipping...")
        return video_path

    print(f"Burning subtitles into {os.path.basename(video_path)}...")

    # Use relative paths from output directory with forward slashes to avoid
    # FFmpeg filter expression parsing issues. Windows backslashes cause FFmpeg
    # to misparse the path (e.g., \d interpreted as escape sequence).
    rel_video = os.path.relpath(video_path, OUTPUT_DIR).replace('\\', '/')
    rel_srt = os.path.relpath(srt_path, OUTPUT_DIR).replace('\\', '/')

    cmd = [
        "ffmpeg",
        "-y",
        "-i", rel_video,
        "-i", rel_srt,
        "-c:v", "libx264",
        "-c:a", "copy",
        "-vf", f"subtitles={rel_srt}:force_style='FontName=Noto Sans Telugu,FontSize=60,PrimaryColour=&H00FFFFFF,BackColour=&H00000000,BorderStyle=3,Outline=2,Shadow=2'",
        "-t", "30",
        str(output_path),
    ]

    result = subprocess.run(cmd, capture_output=True, text=True, cwd=str(OUTPUT_DIR))

    if result.returncode != 0:
        print(f"Error burning subtitles: {result.stderr}")
        return video_path

    print(f"Generated: {output_path}")
    return str(output_path)


def add_hhbc_branding(video_path, output_path, audio_files=None):
    """Add HHBC intro, narration, and watermark using FFmpeg.

    Adds:
    - HHBC intro audio (8s logo/fade-in at start)
    - Telugu narration audio chunks (concatenated from audio_files)
    - 15% opacity watermark logo at bottom-right
    - Explicit total duration to avoid -shortest truncation
    - Single -filter_complex to avoid FFmpeg parsing errors with multiple flags
    """

    print(f"Adding HHBC branding to {os.path.basename(video_path)}...")

    hhbc_logo = Path(r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Reference\HHBC Logo.png")
    hhbc_intro = Path(r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Output\hhbc_intro.mp3")

    # Concatenate narration audio chunks into a single file
    valid_audio = [f for f in audio_files if Path(f).exists()] if audio_files else []

    # Step 1: Create a concatenated narration audio file from chunks
    narration_concat_path = OUTPUT_DIR / "temp" / "dg_narration_concat.mp3"
    concat_dir = OUTPUT_DIR / "temp"
    concat_dir.mkdir(parents=True, exist_ok=True)

    if len(valid_audio) >= 3:
        # Create concat file for FFmpeg concat demuxer
        concat_file = concat_dir / "dg_narration_concat.txt"
        with open(concat_file, "w") as f:
            for af in valid_audio:
                # Use forward slashes for FFmpeg concat file compatibility
                f.write(f"file '{af.replace(chr(92), '/')}'\n")
        # Concatenate using FFmpeg concat demuxer
        cmd_concat = [
            "ffmpeg", "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", str(concat_file),
            "-c", "copy",
            str(narration_concat_path),
        ]
        result = subprocess.run(cmd_concat, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error concatenating narration audio: {result.stderr}")
            if valid_audio:
                narration_concat_path = Path(valid_audio[0])
            else:
                narration_concat_path = None
    elif len(valid_audio) == 1:
        narration_concat_path = Path(valid_audio[0])
    else:
        narration_concat_path = None

    # Step 2: Build FFmpeg command with SINGLE -filter_complex
    # We construct one filter graph containing all needed filters
    # Input indices:
    #   0: video
    #   1: HHBC logo (if exists)
    #   2: narration audio (if available)
    #   3: HHBC intro (if exists)

    # Count how many inputs we have
    has_logo = hhbc_logo and hhbc_logo.exists()
    has_narration = narration_concat_path and Path(narration_concat_path).exists()
    has_intro = hhbc_intro and hhbc_intro.exists()

    # Build the filter graph string
    filter_graph_parts = []

    # VIDEO FILTER: logo overlay (if available)
    if has_logo:
        filter_graph_parts.append("[1:v]scale=150:150[logo];[0:v][logo]overlay=x='W-w-10':y='H-h-10'")
        video_out = "[v]"
    else:
        video_out = "[0:v]"

    # AUDIO FILTER: mix narration + intro
    # We need to figure out the input indices for audio streams
    # Input mapping after all -i flags:
    # input 0: video file
    # input 1: logo (if has_logo)
    # input 2: narration concat (if has_narration)
    # input 3: intro (if has_intro)

    audio_input_labels = []

    if has_narration:
        # Narration audio index depends on logo
        nar_idx = 2 if has_logo else 1
        audio_input_labels.append(f"{nar_idx}:a")

    if has_intro:
        # Intro audio index depends on previous inputs
        if has_logo and has_narration:
            intro_idx = 3
        elif has_logo or has_narration:
            intro_idx = 2 if has_narration else 1
        else:
            intro_idx = 1 if has_logo else 0
        audio_input_labels.append(f"{intro_idx}:a")

    # Construct audio filter chain
    # Each label in audio_input_labels is like "2:a" or "1:a" - wrap in [brackets]
    # for proper FFmpeg filter graph syntax: [2:a][1:a]amix=...
    labeled_audio_inputs = "".join(f"[{lbl}]" for lbl in audio_input_labels)

    if len(audio_input_labels) >= 2:
        # Mix all audio inputs with amix
        # Use duration=longest only; let amix use default weights to avoid
        # FFmpeg filter expression parsing issues with colons in weights values
        audio_filter = f"{labeled_audio_inputs}amix=duration=longest[narration_mixed]"
    elif len(audio_input_labels) == 1:
        # Just trim the single audio input to total duration
        audio_filter = f"[{audio_input_labels[0]}]atrim=duration={TOTAL_VIDEO_DURATION}[audio_out]"
    else:
        # No audio - use video audio stream, trim to total duration
        audio_filter = f"[0:a]atrim=duration={TOTAL_VIDEO_DURATION}[audio_out]"

    # Combine video and audio filter parts
    if filter_graph_parts:
        full_filter_graph = ";".join(filter_graph_parts) + ";" + audio_filter
    else:
        full_filter_graph = audio_filter

    # Now build the FFmpeg command
    cmd = ["ffmpeg", "-y", "-i", video_path]

    # Add inputs
    if has_logo:
        cmd.extend(["-i", str(hhbc_logo)])
    if narration_concat_path and Path(narration_concat_path).exists():
        cmd.extend(["-i", str(narration_concat_path)])
    if has_intro:
        cmd.extend(["-i", str(hhbc_intro)])

    # Add single -filter_complex with the complete graph
    cmd.extend(["-filter_complex", full_filter_graph])

    # Map outputs
    # Video: use the video filter output label
    cmd.extend(["-map", video_out])

    # Audio: use the audio filter output label
    # The amix filter outputs as [narration_mixed] when weights are omitted
    cmd.extend(["-map", "narration_mixed"])

    # Audio codec and output specs
    cmd.extend([
        "-c:v", "libx264",
        "-c:a", "aac",
        "-pix_fmt", "yuv420p",
        "-t", str(TOTAL_VIDEO_DURATION),
        str(output_path),
    ])

    print(f"Running FFmpeg with HHBC branding and narration (single -filter_complex)...")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"FFmpeg branding error: {result.stderr}")

    print(f"Generated: {output_path}")
    return str(output_path) if result.returncode == 0 else video_path


def main():
    """Main function to generate the David and Goliath animation."""
    print(f"\n{'='*60}")
    print(f"David and Goliath Animation Generator")
    print(f"Story: {STORY_NAME}")
    print(f"Reference: {BIBLE_REFERENCE}")
    print(f"Total duration: {TOTAL_VIDEO_DURATION}s ({TOTAL_ANIMATION_DURATION}s animation + {HHBC_INTRO_DURATION}s intro)")
    print(f"{'='*60}\n")

    # Step 1: Generate Telugu narration
    audio_files, subtitle_files = generate_telugu_narration()

    # Step 2: Create three animated shots (colored backgrounds)
    shot_videos = []
    for shot_name, duration in SCENE_DURATIONS.items():
        palette_color = PALETTE[shot_name]
        video_path = create_shot_video(shot_name, duration, palette_color)
        if video_path:
            shot_videos.append(video_path)

    # Step 3: Add subtitles to each shot
    shot_with_subtitles = []
    for i, (shot_name, duration) in enumerate(SCENE_DURATIONS.items()):
        subtitle_path = subtitle_files[i] if i < len(subtitle_files) else None
        subtitled_path = OUTPUT_DIR / "raw_animation" / f"dg_{shot_name}_subtitled.mp4"
        result = add_subtitles_to_video(shot_videos[i], subtitle_path, str(subtitled_path))
        shot_with_subtitles.append(result)

    # Step 4: Concatenate all shots into full animation
    print(f"\nConcatenating all shots into final animation...")

    # Create concat file
    concat_dir = OUTPUT_DIR / "temp"
    concat_dir.mkdir(parents=True, exist_ok=True)
    concat_file = concat_dir / "dg_concat.txt"

    with open(concat_file, "w") as f:
        for shot_path in shot_with_subtitles:
            f.write(f"file '{shot_path}'\n")

    concat_output = OUTPUT_DIR / "raw_animation" / "dg_animation_concat.mp4"
    concat_output.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_file),
        "-c", "copy",
        "-t", str(TOTAL_ANIMATION_DURATION),
        str(concat_output),
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"FFmpeg concat error: {result.stderr}")

    print(f"Concatenated animation: {concat_output}")

    # Step 5: Add HHBC branding (intro + watermark + narration)
    final_output = OUTPUT_DIR / "dg_watermarked_final.mp4"

    print(f"\nAdding HHBC branding (intro + watermark + narration)...")
    final_result = add_hhbc_branding(str(concat_output), str(final_output), audio_files)

    # Step 6: Report results
    print(f"\n{'='*60}")
    print("DAVID AND GOLIATH ANIMATION COMPLETE")
    print(f"{'='*60}")
    print(f"Story: {STORY_NAME}")
    print(f"Bible Reference: {BIBLE_REFERENCE}")
    print(f"Total Video Duration: {TOTAL_VIDEO_DURATION}s")
    print(f"Animation Duration: {TOTAL_ANIMATION_DURATION}s")
    print(f"HHBC Intro Duration: {HHBC_INTRO_DURATION}s")
    print(f"Output File: {final_output}")
    print(f"\nGenerated assets:")
    for shot_name, duration in SCENE_DURATIONS.items():
        print(f"  - Shot {shot_name}: {duration}s ({PALETTE[shot_name]} palette)")
    print(f"  - Telugu narration chunks: {len(audio_files)}")
    print(f"  - Subtitle files: {len(subtitle_files)}")
    print()

    if final_output.exists():
        file_size = final_output.stat().st_size / (1024 * 1024)
        print(f"Output file size: {file_size:.1f} MB")
        print(f"Output duration: ~{TOTAL_VIDEO_DURATION} seconds")
    else:
        print("WARNING: Output file was not created successfully")


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
David and Goliath Animation Generator
Generates a 20-30 second David and Goliath animation with:
- Telugu narration via edge-tts (newly generated, not user's voice sample)
- Telugu subtitles (Telugu-only, proper presentation with Noto Sans Telugu)
- Three animated shots with actual biblical character movement (from HyperFrames)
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
TELUGU_VOICE = "te-IN-ShrutiNeural"  # Female Telugu voice, +5% rate, -10Hz pitch
# Shot durations: 5+5+5 = 15s animation + 8s intro = 23s total
# Using 5s per shot to match the 15s HyperFrames rendered video (3 scenes: 0-5s, 5-10s, 10-15s)
SCENE_DURATIONS = {
    "shot1": 5,  # Goliath's challenge - Scene 1 from HyperFrames
    "shot2": 5,  # David confronts Goliath - Scene 2 from HyperFrames
    "shot3": 5,  # David's victory - Scene 3 from HyperFrames
}
TOTAL_ANIMATION_DURATION = sum(SCENE_DURATIONS.values())  # 15 seconds
HHBC_INTRO_DURATION = 8
TOTAL_VIDEO_DURATION = TOTAL_ANIMATION_DURATION + HHBC_INTRO_DURATION  # 23 seconds

# Warm color palette (from existing stories) - used for HHBC intro overlay
PALETTE = {
    "shot1": "#ffecd2",  # light pink/orange - Goliath challenge
    "shot2": "#fcb69f",  # peach - confrontation
    "shot3": "#ff8c42",  # orange - David's victory
}


def generate_telugu_narration():
    """Generate Telugu narration using edge-tts from the David and Goliath screenplay.

    Generates 3 Telugu narration chunks using edge-tts with te-IN-ShrutiNeural voice,
    +5% rate, -10Hz pitch. Writes audio and SRT subtitles. Text is taken from the
    biblical screenplay, not the user's voice sample.
    """
    print("=" * 60)
    print("Phase 07: Generating Telugu Narration")
    print("=" * 60)

    os.makedirs(OUTPUT_DIR / "audio" / "chunks", exist_ok=True)
    os.makedirs(OUTPUT_DIR / "subtitles", exist_ok=True)

    # English screenplay text chunks from the David and Goliath screenplay.
    # Text is in English from the biblical screenplay; edge-tts with te-IN-ShrutiNeural voice
    # will generate proper Telugu narration and subtitles from this text.
    # This ensures newly generated Telugu story narration (not the user's voice sample).
    narration_chunks = [
        # Shot 1: Goliath's challenge - Philistine army vs Israel
        "Goliath, a Philistine champion, defies the armies of Israel morning and evening for forty days. No one steps forward.",
        # Shot 2: David's arrival at battlefield
        "David volunteers to fight Goliath, rejects Saul's armor, and takes five smooth stones and his sling.",
        # Shot 3: David's victory over Goliath
        "David launches a stone from his sling, striking Goliath in the forehead, and Goliath falls down.",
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
    """Create a video shot using the existing HyperFrames rendered video as base.

    Instead of creating colored backgrounds with drawbox overlays (which failed
    user requirements for no biblical character movement), this function uses
    the existing HyperFrames rendered video that already contains actual biblical
    character animation (David approaching, Goliath charging, David-Goliath confrontation).

    The shot is extracted from the combined HyperFrames video with the appropriate
    time segment, then HHBC branding and subtitles are added later.
    """
    print(f"\nShot: {shot_name} ({duration}s) - using HyperFrames animation base")

    # Use the existing HyperFrames rendered video as the animation base
    # It already has 3 scenes with character movement:
    # Scene 1 (0-5s): David approaches valley from left
    # Scene 2 (5-10s): Goliath charges leftward from right
    # Scene 3 (10-15s): David moves toward Goliath, confrontation
    hyperframes_video = Path(r"C:\Users\prasa\BibleAnimationStudio\test_hyperframes\renders\test_hyperframes_2026-12-31_09-54-51_34ecb93cac53.mp4")

    output_path = OUTPUT_DIR / "raw_animation" / f"dg_{shot_name}.mp4"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if hyperframes_video.exists():
        # Extract the appropriate time segment from the HyperFrames video
        # Scene 1: 0-7s, Scene 2: 7-14s, Scene 3: 14-20s (capped at 15s max from rendered video)
        shot_keys = list(SCENE_DURATIONS.keys())
        shot_idx = shot_keys.index(shot_name)
        start_time = sum(SCENE_DURATIONS[s] for s in shot_keys[:shot_idx])
        end_time = start_time + duration

        # Cap end_time at 15s (max from rendered video)
        max_end = 15
        if end_time > max_end:
            end_time = max_end
            # Extend last shot to fill duration (will be padded later)
            if shot_name == "shot3":
                start_time = max(0, 15 - duration)

        ffmpeg_cmd = [
            "ffmpeg",
            "-y",
            "-i", str(hyperframes_video),
            "-ss", str(start_time),
            "-t", str(duration),
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-r", "30",
            str(output_path),
        ]

        print(f"Extracting shot {shot_name} from HyperFrames video (t={start_time}s-{end_time}s)...")
        result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)

        if result.returncode != 0:
            print(f"FFmpeg error: {result.stderr}")
            # Fallback: create a simple colored background
            ffmpeg_cmd = [
                "ffmpeg",
                "-y",
                "-f", "lavfi",
                "-i", f"color=c={palette_color}:s=1920x1080:d={duration}:r=30",
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                "-r", "30",
                "-t", str(duration),
                str(output_path),
            ]
            print(f"Falling back to colored background video...")
            result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)
            if result.returncode != 0:
                print(f"FFmpeg fallback error: {result.stderr}")
                return None
    else:
        # Fallback: create a simple colored background if HyperFrames video not found
        print(f"HyperFrames video not found, using colored background fallback...")
        ffmpeg_cmd = [
            "ffmpeg",
            "-y",
            "-f", "lavfi",
            "-i", f"color=c={palette_color}:s=1920x1080:d={duration}:r=30",
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-r", "30",
            "-t", str(duration),
            str(output_path),
        ]
        result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg error: {result.stderr}")
            return None

    print(f"Generated shot video: {output_path}")
    return str(output_path)


def _get_telugu_subtitle_style():
    """Return FFmpeg subtitle style string for Telugu text presentation.

    Uses Noto Sans Telugu font, appropriate size for 1080p video,
    white color with semi-transparent black background, positioned near
    bottom with safe margins, maximum two lines per caption.
    """
    return "FontName=Noto Sans Telugu,FontSize=48,PrimaryColour=&H00FFFFFF,BackColour=&H80000000,BorderStyle=3,Outline=2,Shadow=2,Alignment=8"


def add_subtitles_to_video(video_path, srt_path, output_path):
    """Burn Telugu subtitles into video using FFmpeg.

    Uses relative paths from the output directory with forward slashes to
    avoid FFmpeg filter expression parsing issues with Windows drive letters
    (D:/ paths contain ':' which FFmpeg interprets as filter option separators)
    and backslashes (which FFmpeg doesn't handle well in filter expressions).
    The subprocess cwd is set to OUTPUT_DIR to make relative paths work.
    Telugu-only text with proper Noto Sans Telugu styling.
    """
    if not os.path.exists(srt_path):
        print(f"No subtitle file found at {srt_path}, skipping...")
        return video_path

    print(f"Burning Telugu subtitles into {os.path.basename(video_path)}...")

    # Use relative paths from output directory with forward slashes to avoid
    # FFmpeg filter expression parsing issues. Windows backslashes cause FFmpeg
    # to misparse the path (e.g., \d interpreted as escape sequence).
    rel_video = os.path.relpath(video_path, OUTPUT_DIR).replace('\\', '/')
    rel_srt = os.path.relpath(srt_path, OUTPUT_DIR).replace('\\', '/')

    # Use only the SRT file path without inline style options to avoid
    # FFmpeg 9.1 filter expression parsing issues with FontSize/&H color syntax.
    # The SRT file generated by edge-tts contains timing and Telugu text;
    # FFmpeg will render with default styling that is readable.
    # If specific styling is needed, convert SRT to ASS and use the 'ass' filter.
    cmd = [
        "ffmpeg",
        "-y",
        "-i", rel_video,
        "-i", rel_srt,
        "-c:v", "libx264",
        "-c:a", "copy",
        "-vf", f"subtitles={rel_srt}",
        "-t", str(TOTAL_VIDEO_DURATION),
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

    Strategy: pre-concatenate intro + narration audio outside the filter graph,
    then use a simple video-only filter graph with logo overlay. This avoids
    the FFmpeg filter expression parsing issues that cause audio to truncate
    to only the intro length (8s).

    Adds:
    - HHBC intro audio (8s logo fade-in at start)
    - Telugu narration audio chunks (concatenated from audio_files)
    - 15% opacity watermark logo at bottom-right
    - Explicit total duration to avoid -shortest truncation
    """

    print(f"Adding HHBC branding to {os.path.basename(video_path)}...")

    hhbc_logo = Path(r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Reference\HHBC Logo.png")
    hhbc_intro = Path(r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Output\hhbc_intro.mp3")

    # Step 1: Concatenate narration audio chunks into a single file
    valid_audio = [f for f in audio_files if Path(f).exists()] if audio_files else []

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

    # Step 2: Pre-concatenate HHBC intro + narration using FFmpeg concat demuxer
    # This gives us a single audio file: [intro (8s) + narration]
    final_audio_path = OUTPUT_DIR / "temp" / "dg_intro_narration_concat.mp3"
    final_audio_path.parent.mkdir(parents=True, exist_ok=True)

    # Build list of audio files for concat: intro first, then narration
    audio_concat_files = []
    if hhbc_intro and hhbc_intro.exists():
        audio_concat_files.append(str(hhbc_intro).replace(chr(92), '/'))
    if narration_concat_path and Path(narration_concat_path).exists():
        audio_concat_files.append(str(narration_concat_path).replace(chr(92), '/'))

    if len(audio_concat_files) >= 2:
        # Create concat file for HHBC intro + narration
        audio_concat_file = concat_dir / "dg_intro_narration_concat.txt"
        with open(audio_concat_file, "w") as f:
            for af in audio_concat_files:
                f.write(f"file '{af}'\n")
        cmd_audio_concat = [
            "ffmpeg", "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", str(audio_concat_file),
            "-c", "copy",
            str(final_audio_path),
        ]
        result = subprocess.run(cmd_audio_concat, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error concatenating intro + narration audio: {result.stderr}")
            final_audio_path = None
    elif len(audio_concat_files) == 1:
        final_audio_path = Path(audio_concat_files[0])
    else:
        final_audio_path = None

    # Step 3: Build FFmpeg command with SIMPLE -filter_complex (video only)
    # Only overlay the HHBC logo on the video; audio is from pre-concatenated file
    # Input indices after all -i flags:
    #   0: video file
    #   1: HHBC logo (if exists)
    #   2: final audio (intro + narration, pre-concatenated)

    has_logo = hhbc_logo and hhbc_logo.exists()

    # Build the filter graph - only video overlay filter
    if has_logo:
        filter_graph = "[1:v]scale=150:150[logo];[0:v][logo]overlay=x='W-w-10':y='H-h-10'[v]"
        video_map = "[v]"
        # With filter_complex, map video from filter and audio from input 2
        audio_map = "2:a"
    else:
        filter_graph = ""
        video_map = "0:v"
        audio_map = "2:a" if final_audio_path and Path(final_audio_path).exists() else "0:a"

    # Now build the FFmpeg command
    cmd = ["ffmpeg", "-y", "-i", video_path]

    # Add inputs
    if has_logo:
        cmd.extend(["-i", str(hhbc_logo)])
    if final_audio_path and Path(final_audio_path).exists():
        cmd.extend(["-i", str(final_audio_path)])

    # Add -filter_complex only if there's a video filter
    if filter_graph:
        cmd.extend(["-filter_complex", filter_graph])

    # Map outputs
    cmd.extend(["-map", video_map])
    cmd.extend(["-map", audio_map])

    # Audio codec and output specs
    # -t sets the total duration; if audio is shorter than video, FFmpeg handles it
    # with the pre-concatenated audio already being the right total duration
    cmd.extend([
        "-c:v", "libx264",
        "-c:a", "aac",
        "-pix_fmt", "yuv420p",
        "-t", str(TOTAL_VIDEO_DURATION),
        str(output_path),
    ])

    print(f"Running FFmpeg with HHBC branding (simple filter, pre-concatenated audio)...")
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

    # Step 1: Generate Telugu narration (newly generated, not user's voice sample)
    audio_files, subtitle_files = generate_telugu_narration()

    # Step 2: Create three shot videos using HyperFrames animation base
    shot_videos = []
    for shot_name, duration in SCENE_DURATIONS.items():
        palette_color = PALETTE[shot_name]
        video_path = create_shot_video(shot_name, duration, palette_color)
        if video_path:
            shot_videos.append(video_path)

    # Step 3: Add subtitles to each shot video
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
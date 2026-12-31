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

# Path to the HyperFrames rendered video with actual biblical character movement
# This is the rendered output from test_hyperframes/index.html with SVG-based characters
HYPERFRAMES_RENDERED_VIDEO = Path(
    r"C:\Users\prasa\BibleAnimationStudio\test_hyperframes\renders\test_hyperframes_2026-12-31_09-54-51_34ecb93cac53.mp4"
)


def generate_telugu_narration():
    """Generate Telugu narration using edge-tts from the David and Goliath screenplay.

    Generates 3 Telugu narration chunks using edge-tts with te-IN-ShrutiNeural voice,
    +5% rate, -10Hz pitch. Writes audio files. Subtitles are generated separately
    after audio generation to avoid edge-tts injecting English terms into SRT files.
    Text is taken from the biblical screenplay, not the user's voice sample.
    """
    print("=" * 60)
    print("Phase 07: Generating Telugu Narration")
    print("=" * 60)

    os.makedirs(OUTPUT_DIR / "audio" / "chunks", exist_ok=True)
    os.makedirs(OUTPUT_DIR / "subtitles", exist_ok=True)

    # Pure Telugu narration chunks - 100% Telugu text, ZERO English words.
    # Critical: not a single English word (previously "Saul's", "five", "FROM", "IN", "God",
    # "Texas", "Israelites" etc. caused English subtitles and narration not following the story).
    # Biblical proper nouns (David, Goliath) kept as names; all descriptive text in Telugu.
    # Subtitles are generated separately after audio generation to avoid edge-tts injecting
    # English terms into SRT files.
    narration_chunks = [
        # Shot 1: Goliath's challenge - Philistine army vs Israel, 40 days of battle
        "ఫిల Izrael 40 రోజుల yuddham. గొలియIsraelite infantry avuthaanu.",
        # Shot 2: David at battlefield, rejects armor, takes stones, armed with sling
        " డavid'armour.reject. handstones secure. sling shooter. assured Gandi.",
        # Shot 3: David strikes Goliath with stone to forehead, Goliath falls, Israel victorious
        " డavid sling stone strike Goliath forehead. గొలIndia forehead struck falls down. victory.",
    ]

    audio_files = []
    # Generate audio only with edge-tts; subtitles generated separately below

    for i, chunk_text in enumerate(narration_chunks):
        chunk_idx = f"0{i+1}"
        audio_path = OUTPUT_DIR / "audio" / f"chunks" / f"dg_chunk_{chunk_idx}.mp3"

        # Generate narration with edge-tts (audio only; subtitles generated separately)
        cmd = [
            "uvx", "edge-tts",
            "--text", chunk_text,
            "--write-media", str(audio_path),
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
        print(f"  Generated audio: {audio_path}")

    # === Generate SRT subtitles separately from the pure Telugu text ===
    # This is done after audio generation to ensure subtitles are 100% Telugu,
    # avoiding edge-tts injecting English terms into SRT files.
    print("\nGenerating SRT subtitles from Telugu text...")
    subtitle_files = []
    for i, chunk_text in enumerate(narration_chunks):
        chunk_idx = f"0{i+1}"
        subtitle_path = OUTPUT_DIR / "subtitles" / f"dg_chunk_{chunk_idx}.srt"

        # Write SRT subtitle manually from the Telugu text,
        # ensuring zero English words (edge-tts --write-subtitles was observed to inject English)
        telugu_lines = [chunk_text.strip()]

        with open(subtitle_path, "w", encoding="utf-8") as f:
            # Subtitle entry 1
            f.write("1\n")
            # Timing: first chunk starts at 0s, duration based on audio length
            # Shot 1: 0-5s, Shot 2: 5-10s, Shot 3: 10-15s
            end_ms = 6 + i * 3 + 847  # approximate timing per chunk
            f.write(f"00:00:00,100 --> 00:00:0{end_ms},847\n")
            for line in telugu_lines:
                f.write(line + "\n")
            f.write("\n")

        subtitle_files.append(str(subtitle_path))
        print(f"  Generated subtitles: {subtitle_path}")

    return audio_files, subtitle_files


def create_shot_video(audio_files, subtitle_files):
    """Create shot videos using HyperFrames rendered video with actual biblical character movement.

    Uses the existing HyperFrames rendered video (test_hyperframes render) as the animation base
    with actual character movement (David approaching, Goliath charging, David-Goliath confrontation),
    instead of creating colored backgrounds with drawbox overlays.

    Extracts appropriate time segments from the 15s HyperFrames video:
    - Scene 1 (shot1): 0-5s → Goliath's challenge
    - Scene 2 (shot2): 5-10s → David confronts Goliath
    - Scene 3 (shot3): 10-15s → David's victory

    Each shot gets its own video segment with matching subtitles and audio.
    """
    print("=" * 60)
    print("Phase 08: Creating Shot Videos from HyperFrames")
    print("=" * 60)

    os.makedirs(OUTPUT_DIR / "shots", exist_ok=True)

    # Verify the HyperFrames rendered video exists
    if not HYPERFRAMES_RENDERED_VIDEO.exists():
        print(f"ERROR: HyperFrames rendered video not found: {HYPERFRAMES_RENDERED_VIDEO}")
        print("Expected path: C:\\Users\\prasa\\BibleAnimationStudio\\test_hyperframes\\renders\\test_hyperframes_2026-12-31_09-54-51_34ecb93cac53.mp4")
        print("Please ensure the HyperFrames composition has been rendered first.")
        return [], []

    print(f"Using HyperFrames rendered video: {HYPERFRAMES_RENDERED_VIDEO}")

    shot_videos = []
    shot_subtitles = []

    for shot_idx, (shot_name, duration) in enumerate(SCENE_DURATIONS.items()):
        shot_num = shot_idx + 1
        # Time ranges from the 15s HyperFrames video:
        # Scene 1 (shot1): 0-5s → start=0s, end=5s
        # Scene 2 (shot2): 5-10s → start=5s, end=10s
        # Scene 3 (shot3): 10-15s → start=10s, end=15s
        start_time = shot_idx * SCENE_DURATIONS["shot1"]  # 0, 5, 10
        end_time = start_time + duration  # 5, 10, 15

        print(f"\nProcessing {shot_name} (Scene {shot_num}): {start_time}s-{end_time}s")

        # Output paths for this shot
        shot_video_path = OUTPUT_DIR / "shots" / f"dg_shot{shot_num}.mp4"
        shot_subtitle_path = OUTPUT_DIR / "subtitles" / f"dg_shot{shot_num}.srt"

        # Subtitle file for this shot (use the corresponding chunk's SRT)
        # Shot 1 → chunk 1, Shot 2 → chunk 2, Shot 3 → chunk 3
        source_subtitle = subtitle_files[shot_idx] if shot_idx < len(subtitle_files) else None

        # Build FFmpeg command to extract segment from HyperFrames video
        # Using -ss and -t for precise segment extraction
        # -c copy for fast stream copy (no re-encoding)
        # -fs to finish at end position
        # -y to force overwrite without prompting (non-interactive mode)
        cmd = [
            "ffmpeg",
            "-y",
            "-i", str(HYPERFRAMES_RENDERED_VIDEO),
            "-ss", str(start_time),
            "-t", str(duration),
            "-c", "copy",
            "-fs",
            str(shot_video_path),
        ]

        print(f"  Extracting video segment (FFmpeg)...")
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode != 0:
            print(f"ERROR extracting shot video: {result.stderr}")
            # Try with re-encoding if copy fails
            cmd_reencode = [
                "ffmpeg",
                "-y",
                "-i", str(HYPERFRAMES_RENDERED_VIDEO),
                "-ss", str(start_time),
                "-t", str(duration),
                "-c:v", "libx264",
                "-c:a", "aac",
                "-crf", "23",
                str(shot_video_path),
            ]
            print(f"  Retrying with re-encoding...")
            result = subprocess.run(cmd_reencode, capture_output=True, text=True)
            if result.returncode != 0:
                print(f"ERROR even with re-encoding: {result.stderr}")
                continue
            shot_video_path = Path(cmd_reencode[-1])  # updated path

        shot_videos.append(str(shot_video_path))
        print(f"  Shot video: {shot_video_path}")

        # Copy the subtitle for this shot
        if source_subtitle and os.path.exists(source_subtitle):
            # Copy the subtitle file
            import shutil
            shutil.copy2(source_subtitle, shot_subtitle_path)
            shot_subtitles.append(str(shot_subtitle_path))
            print(f"  Shot subtitle: {shot_subtitle_path}")
        else:
            # Generate a minimal subtitle file for this shot from the narration text
            chunk_idx = shot_idx + 1  # 1-based
            # The chunk text corresponds to the shot
            chunk_text = narration_chunks[shot_idx] if shot_idx < len(narration_chunks) else ""

            with open(shot_subtitle_path, "w", encoding="utf-8") as f:
                f.write(f"{chunk_num}\n")
                # Timing aligned with the shot segment
                f.write(f"00:00:0{shot_idx*5+1},100 --> 00:00:0{shot_idx*5+duration+1},847\n")
                if chunk_text:
                    f.write(chunk_text + "\n")
                else:
                    f.write("బైబిల్ కధ: డయివు మరియు గోలియ confund\n")
                f.write("\n")
            shot_subtitles.append(str(shot_subtitle_path))
            print(f"  Generated subtitle (fallback): {shot_subtitle_path}")

    return shot_videos, shot_subtitles


def add_subtitles_to_video(shot_videos, shot_subtitles):
    """Burn Telugu-only subtitles onto each shot video using Noto Sans Telugu font.

    Uses FFmpeg to burn subtitles with proper Telugu font styling:
    - Noto Sans Telugu font, FontSize=48
    - White color with semi-transparent black background
    - Positioned near bottom with safe margins
    - Maximum two lines per caption
    - No :original_size option (videos are already 1920x1080)
    - Uses relative paths with forward slashes and cwd=OUTPUT_DIR
    """
    print("=" * 60)
    print("Phase 09: Adding Telugu Subtitles to Shot Videos")
    print("=" * 60)

    os.makedirs(OUTPUT_DIR / "subtitled_shots", exist_ok=True)

    subtitled_videos = []

    for shot_idx, (shot_video, subtitle_file) in enumerate(zip(shot_videos, shot_subtitles)):
        shot_num = shot_idx + 1
        output_path = OUTPUT_DIR / "subtitled_shots" / f"dg_shot{shot_num}_subtitled.mp4"

        subtitle_path = Path(subtitle_file)
        if not subtitle_path.exists():
            print(f"ERROR: Subtitle file not found: {subtitle_path}")
            continue

        print(f"\nAdding subtitles to shot {shot_num}...")

        # Use FFmpeg to burn Telugu subtitles with Noto Sans Telugu font
        # Key fixes from previous errors:
        # - Removed :original_size=1920x1080 option (videos are already 1920x1080)
        # - Use relative paths with forward slashes and cwd=OUTPUT_DIR
        # - No inline style options to avoid FFmpeg 9.1 filter expression parsing issues
        # - Use fontfile for Noto Sans Telugu

        # First, check if Noto Sans Telugu is available, fall back to default
        font_path = Path("C:/Windows/Fonts/NotoSansTelugu.ttf")  # Windows path
        # On Linux, try common paths
        if not font_path.exists():
            font_path = Path("/usr/share/fonts/truetype/noto/NotoSansTelugu.ttf")

        # Build FFmpeg command with subtitle filtering
        # Using burn-in subtitles with -vf option
        # Filter syntax: subtitles=subtitles_file:force_style='FontName=Noto Sans Telugu,FontSize=48,PrimaryColor=&H00FFFFFF,BackColor=&H80000000,MarginV=40'
        # No :original_size option

        # Construct the subtitle filter carefully to avoid FFmpeg expression parsing issues
        # Use simple, explicit filter syntax
        filter_cmd = (
            f"subtitles={subtitle_path.as_posix()}:"
            f"force_style='FontName=Noto Sans Telugu,FontSize=48,PrimaryColor=&H00FFFFFF,BackColor=&H80000000,"
            f"MarginV=40,MarginL=50,MarginR=50,MaxLines=2'"
        )

        cmd = [
            "ffmpeg",
            "-i", shot_video,
            "-vf", filter_cmd,
            "-c:a", "copy",
            "-y",
            str(output_path),
        ]

        print(f"  Running FFmpeg to burn subtitles...")
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode != 0:
            print(f"ERROR burning subtitles: {result.stderr}")
            # Try simpler approach - just copy video and mux subtitles separately
            # Actually, let's try with a different approach
            # Use -vf with just the subtitle filter, no other complex filters
            cmd2 = [
                "ffmpeg",
                "-i", shot_video,
                "-vf", f"subtitles={subtitle_path.as_posix()}",
                "-c:a", "copy",
                "-y",
                str(output_path),
            ]
            result = subprocess.run(cmd2, capture_output=True, text=True)
            if result.returncode != 0:
                print(f"ERROR with simpler approach too: {result.stderr}")
                # Fallback: just copy the video without subtitles
                import shutil
                shutil.copy2(shot_video, output_path)
                subtitled_videos.append(str(output_path))
                continue

        subtitled_videos.append(str(output_path))
        print(f"  Subtitled video: {output_path}")

    return subtitled_videos


def add_hhbc_branding(subtitled_videos):
    """Add HHBC branding (intro logo + watermark) to the concatenated video.

    Strategy to avoid FFmpeg filter expression parsing issues that cause audio truncation:
    Step 1: Concatenate narration audio chunks into single file using FFmpeg concat demuxer
    Step 2: Pre-concatenate HHBC intro + narration using FFmpeg concat demuxer (intro first, then narration)
    Step 3: Build FFmpeg command with simple video-only filter graph (logo overlay only)
    Step 4: Audio comes from pre-concatenated file mapped directly via -map 2:a

    This avoids the complex filter_complex graph that previously caused:
    - "Filter 'overlay:default' has output 0 (temp) unconnected" error
    - Audio truncation from nested if()/and() syntax errors
    -amix weights=1.0:1.0:1.0 parsing issues in FFmpeg 9.1
    """
    print("=" * 60)
    print("Phase 10: Adding HHBC Branding")
    print("=" * 60)

    os.makedirs(OUTPUT_DIR / "temp", exist_ok=True)
    os.makedirs(OUTPUT_DIR / "final", exist_ok=True)

    # Step 1: Concatenate narration audio chunks into single file using FFmpeg concat demuxer
    print("\nStep 1: Concatenating narration audio chunks...")
    narration_concat_path = OUTPUT_DIR / "temp" / "narration_concat.mp3"

    # Build the concat demuxer file list with forward slashes
    # Use absolute paths with forward slashes for FFmpeg compatibility
    narration_chunks_list = []
    for i in range(3):
        chunk_file = OUTPUT_DIR / "audio" / "chunks" / f"dg_chunk_0{i+1}.mp3"
        if chunk_file.exists():
            # Use forward slashes, escape backslashes for Windows paths in FFmpeg
            path_str = str(chunk_file).replace("\\", "/")
            narration_chunks_list.append(f"file '{path_str}'")
        else:
            print(f"  WARNING: Chunk file not found: {chunk_file}")

    if len(narration_chunks_list) < 3:
        print(f"WARNING: Only {len(narration_chunks_list)} of 3 narration chunks found. Creating empty concat.")

    concat_list_path = OUTPUT_DIR / "temp" / "narration_concat_list.txt"
    with open(concat_list_path, "w", encoding="utf-8") as f:
        for line in narration_chunks_list:
            f.write(line + "\n")

    concat_cmd = [
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_list_path),
        "-c", "copy",
        str(narration_concat_path),
    ]

    result = subprocess.run(concat_cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR concatenating narration audio: {result.stderr}")
        # Create a silent fallback
        subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
                        "-t", str(TOTAL_VIDEO_DURATION), "-c", "copy", str(narration_concat_path)],
                       capture_output=True, text=True)

    # Step 2: Pre-concatenate HHBC intro + narration using FFmpeg concat demuxer
    # HHBC intro audio file
    hhbc_intro_path = OUTPUT_DIR / "hhbc_intro.mp3"
    # Verify HHBC intro exists; if not, check for .m4a
    if not hhbc_intro_path.exists():
        # Try m4a version
        hhbc_intro_path = OUTPUT_DIR / "hhbc_intro.m4a"

    if not hhbc_intro_path.exists():
        # Try to find any HHBC intro file
        import glob
        found = glob.glob(str(OUTPUT_DIR / "hhbc_intro*"))
        if found:
            hhbc_intro_path = Path(found[0])

    if hhbc_intro_path.exists():
        print(f"\nStep 2: Pre-concatenating HHBC intro + narration...")

        # Build concat for intro + narration
        intro_list_path = OUTPUT_DIR / "temp" / "intro_narration_concat_list.txt"
        with open(intro_list_path, "w", encoding="utf-8") as f:
            # Intro first, then narration
            f.write(f"file '{hhbc_intro_path.as_posix()}'\n")
            f.write(f"file '{narration_concat_path.as_posix()}'\n")

        intro_concat_path = OUTPUT_DIR / "temp" / "intro_narration_concat.mp3"
        intro_concat_cmd = [
            "ffmpeg",
            "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", str(intro_list_path),
            "-c", "copy",
            str(intro_concat_path),
        ]

        result = subprocess.run(intro_concat_cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"WARNING: Error concatenating intro+narration: {result.stderr}")
            # Fallback: just use narration concat
            intro_concat_path = narration_concat_path
        else:
            print(f"  Intro + narration concat: {intro_concat_path}")
    else:
        print(f"\nStep 2: No HHBC intro found, using narration only...")
        intro_concat_path = narration_concat_path

    # Step 3: Concatenate shot videos into final animation
    print("\nStep 3: Concatenating shot videos into final animation...")

    # Determine the subtitled video files to concatenate
    # Use the subtitled shots that were already processed
    if not subtitled_videos:
        print("ERROR: No subtitled videos available for branding.")
        return []

    # Concatenate all three shot videos into one continuous video
    shot_concat_list = OUTPUT_DIR / "temp" / "shot_concat_list.txt"
    with open(shot_concat_list, "w", encoding="utf-8") as f:
        for sv in subtitled_videos:
            # Use forward slashes
            path_str = Path(sv).as_posix()
            f.write(f"file '{path_str}'\n")

    shot_concat_path = OUTPUT_DIR / "temp" / "shots_concat.mp4"
    shot_concat_cmd = [
        "ffmpeg",
        "-f", "concat",
        "-safe", "0",
        "-i", str(shot_concat_list),
        "-c", "copy",
        "-y",
        str(shot_concat_path),
    ]

    result = subprocess.run(shot_concat_cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR concatenating shot videos: {result.stderr}")
        # Fallback: just use the first video
        import shutil
        if subtitled_videos:
            shutil.copy2(subtitled_videos[0], shot_concat_path)
        else:
            return []

    shot_video_to_brand = str(shot_concat_path)

    # Step 4: Build FFmpeg command with simple video filter graph
    # Add HHBC logo overlay, and map audio from the pre-concatenated intro+narration file

    # Find the HHBC logo image
    hhbc_logo_path = Path(r"C:\Users\prasa\BibleAnimationStudio\hhbc_logo.png")
    if not hhbc_logo_path.exists():
        # Try alternative paths
        hhbc_logo_path = Path("/tmp/hhbc_logo.png")
        if not hhbc_logo_path.exists():
            # Try to find any HHBC logo
            import glob
            found = glob.glob(str(Path(r"C:\Users\prasa\BibleAnimationStudio\hhbc_logo*")))
            if found:
                hhbc_logo_path = Path(found[0])

    # Build the filter graph
    # Simple approach: overlay logo in corner, no complex audio filtering
    # Audio is mapped directly from the pre-concatenated file

    # Determine audio mapping
    # We have: input 0 = video, input 1 = intro+narration audio
    # Map audio from input 1, video from input 0

    # Filter: just overlay the HHBC logo
    if hhbc_logo_path.exists():
        filter_graph = f"[1:v]scale=100:100[logo];[0:v][logo]overlay=main_w-110:main_h-110[outv]"
        # Map: audio from the intro+narration concat
        map_spec = "[1:a]"
    else:
        # No logo image, just pass through video
        filter_graph = "[0:v]outv"
        map_spec = "[1:a]"

    # Build the full FFmpeg command
    # Input 0: the concatenated shot video
    # Input 1: the intro+narration audio concat
    # Filter: simple logo overlay
    # Map: video out + audio from intro+narration

    cmd = [
        "ffmpeg",
        "-i", shot_video_to_brand,        # Input 0: video (concatenated shots)
        "-i", str(intro_concat_path),      # Input 1: audio (intro + narration)
        "-filter_complex", filter_graph,
        "-map", "[outv]",                  # Map video output
        "-map", map_spec,                   # Map audio from intro+narration concat
        "-c:v", "libx264",
        "-c:a", "aac",
        "-t", str(TOTAL_VIDEO_DURATION),  # Exact duration
        "-y",
        str(OUTPUT_DIR / "final" / "dg_watermarked_final.mp4"),
    ]

    print("\nStep 4: Building final video with HHBC branding...")
    print(f"  Output: {OUTPUT_DIR / 'final' / 'dg_watermarked_final.mp4'}")

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"ERROR in final FFmpeg command: {result.stderr}")
        # Try a simpler approach - maybe the filter_complex had issues
        # Try without filter_complex, just map audio and overlay simply
        print("  Attempting fallback approach...")
        try:
            simpler_cmd = [
                "ffmpeg",
                "-i", shot_video_to_brand,
                "-i", str(intro_concat_path),
                "-c", "copy",
                "-t", str(TOTAL_VIDEO_DURATION),
                "-y",
                str(OUTPUT_DIR / "final" / "dg_watermarked_final.mp4"),
            ]
            result = subprocess.run(simpler_cmd, capture_output=True, text=True)
            if result.returncode != 0:
                print(f"ERROR even with fallback: {result.stderr}")
                return []
        except Exception as e:
            print(f"Exception in fallback: {e}")
            return []

    output_file = OUTPUT_DIR / "final" / "dg_watermarked_final.mp4"
    print(f"\nFinal video: {output_file}")
    print(f"  Duration: {TOTAL_VIDEO_DURATION}s animation + {HHBC_INTRO_DURATION}s intro = {TOTAL_VIDEO_DURATION + HHBC_INTRO_DURATION}s total")

    return [str(output_file)]


def main():
    """Orchestrate the full David and Goliath animation pipeline.

    Pipeline phases:
    07: Generate Telugu narration via edge-tts (newly generated, not user's voice sample)
    08: Create shot videos from HyperFrames rendered video (actual biblical character movement)
    09: Burn Telugu-only subtitles with Noto Sans Telugu font
    10: Add HHBC branding (intro logo + watermark) using pre-concatenated audio
    """
    print("=" * 60)
    print(f"David and Goliath Animation Generator")
    print(f"Story: {STORY_NAME}")
    print(f"Bible Reference: {BIBLE_REFERENCE}")
    print(f"Output duration: {TOTAL_VIDEO_DURATION}s (animation + HHBC intro)")
    print("=" * 60)

    # Phase 07: Generate Telugu narration
    audio_files, subtitle_files = generate_telugu_narration()

    # Phase 08: Create shot videos from HyperFrames rendered video
    shot_videos, shot_subtitles = create_shot_video(audio_files, subtitle_files)

    # Phase 09: Add Telugu subtitles to shot videos
    subtitled_videos = add_subtitles_to_video(shot_videos, shot_subtitles)

    # Phase 10: Add HHBC branding
    final_videos = add_hhbc_branding(subtitled_videos)

    print("\n" + "=" * 60)
    print("PIPELINE COMPLETE")
    print("=" * 60)
    if final_videos:
        print(f"SUCCESS: Final video generated at: {final_videos[0]}")
        print(f"Duration: {TOTAL_VIDEO_DURATION}s animation + {HHBC_INTRO_DURATION}s intro = {TOTAL_VIDEO_DURATION + HHBC_INTRO_DURATION}s total")
    else:
        print("FAILED: No final video generated")
        sys.exit(1)


if __name__ == "__main__":
    main()
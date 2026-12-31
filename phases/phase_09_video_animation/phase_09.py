#!/usr/bin/env python3
"""
Phase 09: Video Animation
Renders the HyperFrames composition to MP4 video using npx hyperframes render.
Combines scene animations, character movements, and timing data into final video.

Reads: phase_08_output/scene_animation_data.json, index.html (HyperFrames composition)
Writes: renders/<timestamp>_david-and-goliath.mp4
"""

import json
import os
import subprocess
from datetime import datetime

# Project root and output directories
PROJECT_ROOT = r"C:\Users\prasa\BibleAnimationStudio"
PHASE08_OUTPUT_DIR = os.path.join(PROJECT_ROOT, "phases", "phase_08_scene_animation", "phase_08_output")
TEST_HYPERFRAMES_DIR = os.path.join(PROJECT_ROOT, "test_hyperframes")
RENDERS_DIR = os.path.join(PROJECT_ROOT, "renders")

def ensure_renders_dir():
    """Ensure the renders directory exists."""
    os.makedirs(RENDERS_DIR, exist_ok=True)


def get_scene_animation_data():
    """Load scene animation data from Phase 08 output."""
    data_path = os.path.join(PHASE08_OUTPUT_DIR, "scene_animation_data.json")
    if os.path.exists(data_path):
        with open(data_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None


def render_hyperframes_composition():
    """Render the HyperFrames composition to MP4."""
    print("=" * 60)
    print("Phase 09: Video Animation")
    print("=" * 60)
    print("Rendering HyperFrames composition to MP4...")

    ensure_renders_dir()

    # Generate timestamp for output filename
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output_path = os.path.join(
        RENDERS_DIR,
        f"david-and-goliath_{timestamp}.mp4"
    )

    # Check if the test_hyperframes composition exists and has index.html
    index_html = os.path.join(TEST_HYPERFRAMES_DIR, "index.html")
    if not os.path.exists(index_html):
        print(f"ERROR: HyperFrames index.html not found at {index_html}")
        print("Cannot render without a valid HyperFrames composition.")
        return False

    # Run npx hyperframes render to render the composition to MP4
    print(f"Rendering composition from: {index_html}")
    print(f"Output will be saved to: {output_path}")

    try:
        # Change to the test_hyperframes directory and run the render command
        result = subprocess.run(
            ["npx", "hyperframes", "render"],
            cwd=TEST_HYPERFRAMES_DIR,
            capture_output=True,
            text=True,
            timeout=600000  # 10 minute timeout for rendering
        )

        if result.returncode == 0:
            print("✓ Rendering completed successfully")
            print(result.stdout)
            if result.stderr:
                print("STDERR:", result.stderr)
        else:
            print(f"✗ Rendering failed with return code: {result.returncode}")
            print("STDOUT:", result.stdout)
            print("STDERR:", result.stderr)
            return False

        # Check if the output file was created
        if os.path.exists(output_path):
            print(f"\n✓ Render video saved to: {output_path}")
            # Get file size
            file_size = os.path.getsize(output_path)
            print(f"  File size: {file_size:,} bytes ({file_size/1024:.1f} KB)")
            return True
        else:
            print("⚠ Render reported success but output file not found at expected path")
            # List files in renders directory
            if os.path.exists(RENDERS_DIR):
                files = os.listdir(RENDERS_DIR)
                mp4_files = [f for f in files if f.endswith(".mp4")]
                if mp4_files:
                    print("MP4 files in renders directory:")
                    for f in mp4_files:
                        fpath = os.path.join(RENDERS_DIR, f)
                        fsize = os.path.getsize(fpath)
                        print(f"  - {f} ({fsize:,} bytes)")
            return False

    except subprocess.TimeoutExpired:
        print("✗ Rendering timed out after 10 minutes")
        return False
    except Exception as e:
        print(f"✗ Error during rendering: {e}")
        return False


def main():
    """Run Phase 09 video animation rendering."""
    # Verify required inputs exist
    scene_data = get_scene_animation_data()
    if scene_data:
        print(f"Scene animation data found: {len(scene_data['scenes'])} scenes")
        for scene in scene_data['scenes']:
            print(f"  - {scene['character']}: start={scene['data_attributes']['data-start']}s, "
                  f"duration={scene['data_attributes']['data-duration']}s")
    else:
        print("WARNING: No Phase 08 scene animation data found, proceeding anyway")

    # Render the HyperFrames composition
    success = render_hyperframes_composition()

    print("=" * 60)
    if success:
        print("Phase 09 complete: Video animation rendering finished")
    else:
        print("Phase 09: Rendering encountered errors (see above)")
    print("=" * 60)


if __name__ == "__main__":
    main()
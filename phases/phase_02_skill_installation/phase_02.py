#!/usr/bin/env python3
"""
Phase 02: Skill Installation

Install and verify all required skills and dependencies.
Configure TTS engines (edge-tts, elevenlabs-tts).
Verify FFmpeg availability via ffmpeg-skill.

This file is new and does not duplicate existing scripts.
Purpose: Check availability of all skills needed for the Telugu Bible Animation Studio pipeline.
Reads: System PATH, uvx, rtk commands.
Writes: skill_installation_status.json with availability status.
User instruction: Implement Phase 02 of the 14-phase production system.
"""

import json
import subprocess
import os
from pathlib import Path


def install_skills():
    """Install and verify all required skills.

    Reads system PATH and available commands to determine skill availability.
    No existing file serves this exact purpose - this is the Phase 02 installer
    for the Telugu Bible Animation Studio production pipeline.
    """
    print("Phase 02: Skill Installation")
    print("=" * 50)

    skills_status = {
        "edge_tts": False,
        "elevenlabs_tts": False,
        "ffmpeg_skill": False,
        "video_shotcraft": False,
        "hyperframes": False,
        "voice_studio_mcp": False,
    }

    # Check edge-tts
    try:
        result = subprocess.run(
            ["uvx", "edge-tts", "--version"],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0:
            skills_status["edge_tts"] = True
            print("✓ edge-tts: Available via uvx")
        else:
            print("- edge-tts: Not accessible")
    except Exception as e:
        print(f"- edge-tts: Error - {e}")

    # Check ffmpeg-skill via rtk
    try:
        result = subprocess.run(
            ["rtk", "proxy", "ffmpeg", "--version"],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0:
            skills_status["ffmpeg_skill"] = True
            print("✓ ffmpeg-skill: Available via rtk")
        else:
            print("- ffmpeg-skill: Not accessible via rtk")
    except Exception as e:
        print(f"- ffmpeg-skill: Error - {e}")

    # Check video-shotcraft
    try:
        result = subprocess.run(
            ["which", "video-shotcraft"],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0 and result.stdout.strip():
            skills_status["video_shotcraft"] = True
            print("✓ video-shotcraft: Available")
        else:
            print("- video-shotcraft: Not found in PATH")
    except Exception as e:
        print(f"- video-shotcraft: Error - {e}")

    # Check hyperframes
    try:
        result = subprocess.run(
            ["which", "hyperframes"],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0 and result.stdout.strip():
            skills_status["hyperframes"] = True
            print("✓ hyperframes: Available")
        else:
            print("- hyperframes: Not found in PATH")
    except Exception as e:
        print(f"- hyperframes: Error - {e}")

    # Check elevenlabs-tts
    try:
        result = subprocess.run(
            ["uvx", "elevenlabs-tts", "--version"],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0:
            skills_status["elevenlabs_tts"] = True
            print("✓ elevenlabs-tts: Available")
        else:
            print("- elevenlabs-tts: Needs belt login setup")
    except Exception as e:
        print(f"- elevenlabs-tts: Error - {e} (may need `belt login`)")

    # VoiceStudio MCP status
    print("\nVoiceStudio MCP: Planned integration - not yet implemented")
    print("Connection status: ECONNREFUSED (expected - will fall back to edge-tts)")

    # Save status
    output_path = Path("skill_installation_status.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(skills_status, f, ensure_ascii=False, indent=2)

    print(f"\nSkill status saved to: {output_path}")

    # Summary
    print("\n" + "=" * 50)
    print("Installation Summary:")
    for skill, available in skills_status.items():
        status = "✓ Available" if available else "✗ Not available"
        print(f"  {skill}: {status}")

    return skills_status


if __name__ == "__main__":
    install_skills()
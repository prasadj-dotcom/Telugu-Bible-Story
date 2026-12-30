#!/usr/bin/env python3
"""
Generate animated Bible story videos from the existing scripts.
Uses ffmpeg to create videos with scene content and on-screen Telugu text.
"""

import subprocess
import os
import sys

OUTPUT_DIR = r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Output"
HHBC_LOGO = os.path.join(r"D:\YouTube Project\HHBC Channel\Youtube Shot Videos\Reference", "HHBC Logo.png")

# Warm color palette
PALETTE = {
    "scene1": "#ffecd2",  # Light pink/orange warm
    "scene2": "#fcb69f",  # Peach
    "scene3": "#ff8c42",  # Orange
    "scene4": "#e53935",  # Deep red
}

# Bible stories configuration
STORIES = {
    "noah": {
        "name": "Noah's Ark",
        "key_scripture": "Genesis 7:17",
        "scenes": [
            {"number": 1, "title": "Wickedness on earth", "duration": 10, "color": "scene1", "telugu_text": "పరమే వినియోలు వীরుడు విశ్వం"},
            {"number": 2, "title": "Ark instruction", "duration": 15, "color": "scene2", "telugu_text": "Noah receives God's instruction to build the ark"},
            {"number": 3, "title": "Animals enter ark", "duration": 15, "color": "scene3", "telugu_text": "Animals enter the ark two by two"},
            {"number": 4, "title": "Rainbow covenant", "duration": 15, "color": "scene4", "telugu_text": "Rainbow covenant appears after the flood"},
        ]
    },
    "jonah": {
        "name": "Jonah and the Whale",
        "key_scripture": "Jonah 1:17",
        "scenes": [
            {"number": 1, "title": "Flee to Tarshish", "duration": 10, "color": "scene1", "telugu_text": "Jonah tries to flee from God by sailing to Tarshish"},
            {"number": 2, "title": "Storm", "duration": 10, "color": "scene2", "telugu_text": "Storm tosses the ship, waves crash wildly"},
            {"number": 3, "title": "Thrown overboard", "duration": 10, "color": "scene3", "telugu_text": "Jonah thrown overboard, swallowed by great fish"},
            {"number": 4, "title": "Prayer from fish", "duration": 15, "color": "scene4", "telugu_text": "Jonah prays from inside the fish"},
        ]
    },
    "good-shepherd": {
        "name": "The Good Shepherd",
        "key_scripture": "John 10:11",
        "scenes": [
            {"number": 1, "title": "Watch at night", "duration": 15, "color": "scene1", "telugu_text": "Shepherd watches over flock at night"},
            {"number": 2, "title": "Protect from wolf", "duration": 10, "color": "scene2", "telugu_text": "Shepherd protects flock from approaching wolf"},
            {"number": 3, "title": "Carry lamb", "duration": 10, "color": "scene3", "telugu_text": "Shepherd carries lamb close and cares for it"},
            {"number": 4, "title": "Lead to pastures", "duration": 10, "color": "scene4", "telugu_text": "Shepherd leads flock to green pastures"},
        ]
    }
}
# Scene Template

**Scene Number**: `{scene_number}`  
**Setting**: `{detailed_location_description}`  
**Time of Day**: `{time_of_day}`  
**Characters Present**: `{list of character names}`

## Visual Description

**Background elements**: {Key background details, architecture, environment}
**Lighting**: {Description of lighting conditions, time-of-day lighting, mood}
**Color scheme**: {Primary colors, mood lighting colors}

## Action Description

**Primary action**: {What the main character(s) are doing}
**Secondary actions**: {Other movements or activities in the scene}
**Camera angle**: {Perspective, camera position, movement}

## Dialogue

**Speaker**: `{character_name}`  
**Dialogue text (Telugu)**: `{telugu_dialogue}`  
**English translation**: `{optional_english_translation}`  
**Subtitle timing**: {if known, HH:MM:SS,ms range}

## TTS Chunk Assignment

This scene's dialogue should be split into TTS chunks using `chunk_text()`:
- Chunk size: ~120 Telugu characters
- Split at sentence boundaries (।, ?, !)
- Assign chunk IDs: `scene_{scene_number}_chunk_{n:02d}`
- Output files: `audio/scene_{scene_number}_chunk_{n:02d}.mp3`

## Image Generation Prompt

```
{character_name} in {setting}, {action}, {lighting}, 
{style description}, 16:9 aspect ratio, 1920x1080 resolution, 
high quality animation still, consistent character design
```

## FFmpeg Operations (for this scene)

- **Caption addition**: Add subtitles to video clip
- **Duration adjustment**: Match audio duration to scene length
- **Color correction**: Ensure consistent look across scenes
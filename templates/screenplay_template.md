# Screenplay Template

**Story**: `{STORY_NAME}`  
**Biblical Reference**: `{BIBLE_REFERENCE}`  
**Duration**: `{VIDEO_DURATION}`

## Three-Act Structure

### Act 1: Setup (Approximately 1/3 of total duration)
- **Opening scene**: Introduce the setting and main characters
- **Inciting incident**: The event that propels the story forward
- **Key dialogue**: Establish motivations and conflicts

### Act 2: Confrontation (Approximately 1/3 of total duration)
- **Rising action**: Challenges and obstacles for the main characters
- **Midpoint**: A major turning point that changes the direction of the story
- **Low point**: The darkest moment before the resolution

### Act 3: Resolution (Approximately 1/3 of total duration)
- **Climax**: The final confrontation or decision point
- **Resolution**: How the story concludes and characters are changed
- **Closing scene**: Final image or sentiment

## Scene Details Format

Each scene should follow this format:

```
### Scene {number}: {Setting Description}

**Time of day**: {e.g., "Daybreak", "Evening"}
**Characters present**: {List names}
**Location**: {Detailed description}

**Action**: {What happens visually}

**Dialogue**:
- {Character name}: {Dialogue text in Telugu}
  - *Subtitle: {English translation if needed}*

**Stage directions**: {Movement, expressions, actions}

**Key visual elements**: {Important visual details for image generation}
```

## Telugu Narration Segments

Break the screenplay into chunks suitable for TTS generation using the `chunk_text()` pattern:
- Maximum 120 Telugu characters per chunk
- Split at sentence boundaries (।, ?, !)
- Preserve natural pacing for narration
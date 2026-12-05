def generate_brief(topic, language="Hindi", duration="12–15 Minutes"):
    if not topic or not topic.strip():
        raise ValueError("Documentary topic is required.")
    return f"""KAALREKH — DOCUMENTARY PRODUCTION BRIEF

TOPIC: {topic.strip()}
LANGUAGE: {language}
TARGET DURATION: {duration}

PRODUCTION PLAN
1. Research the topic using credible primary and secondary sources.
2. Cross-check dates, names, quotations and disputed claims.
3. Separate established evidence from hypotheses and legends.
4. Write a structured documentary script with source notes.
5. Prepare narration and pronunciation notes.
6. Create a visual shot list, maps and animation plan.
7. Use properly licensed music, images and sound effects.
8. Edit narration, visuals, music and subtitles.
9. Review factual accuracy, audio levels and export quality.

PLANNED DELIVERABLES
- Documentary script and source notes
- Voiceover audio
- Visual/shot plan
- Edited 1080p video
- 1280x720 thumbnail

STATUS
This is a production brief, not a completed documentary.
AI research, voiceover, visual generation and rendering integrations
must be connected and tested separately.
"""

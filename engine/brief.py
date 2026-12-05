def generate_brief(topic, language="Hindi", duration="12–15 Minutes"):
    if not topic.strip():
        raise ValueError("Documentary topic is required.")

    return f"""
KAALREKH — DOCUMENTARY PRODUCTION BRIEF

TOPIC: {topic}
LANGUAGE: {language}
DURATION: {duration}

PRODUCTION PLAN

1. Historical research using credible sources.
2. Cross-check dates, names and historical claims.
3. Write a detailed documentary script.
4. Prepare natural Hindi narration.
5. Plan cinematic historical visuals.
6. Prepare maps and animations.
7. Add licensed background music and sound effects.
8. Edit video and synchronize narration.
9. Add subtitles.
10. Perform final quality checks.

DELIVERABLES

- Documentary script
- Voiceover audio
- Cinematic video
- Thumbnail (1280×720)
- Final video (1080p)

NOTE: This brief is a production plan.
AI research, voiceover and rendering integrations
must be connected separately.
"""

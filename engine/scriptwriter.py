
def generate_script(topic, research, language="Hindi", duration="12–15 Minutes"):
    if not topic.strip():
        raise ValueError("Documentary topic is required.")

    if not research.strip():
        raise ValueError("Research content is required.")

    word_target = 1800 if duration == "12–15 Minutes" else 2500

    return f"""
KAALREKH — DOCUMENTARY SCRIPT

TOPIC: {topic}
LANGUAGE: {language}
DURATION: {duration}

INSTRUCTIONS:
Write a complete documentary narration of approximately
{word_target} words in {language}.

Use the following research as the factual foundation:

{research}

SCRIPT STRUCTURE:

1. Powerful cinematic opening hook.
2. Historical background.
3. Main discoveries and evidence.
4. Important events and explanations.
5. Different historical interpretations.
6. Evidence-based fact checking.
7. Unanswered questions.
8. Memorable documentary conclusion.

IMPORTANT:
- Write natural, engaging narration.
- Maintain historical accuracy.
- Do not invent dates, quotations or evidence.
- Clearly identify disputed theories.
- Do not present speculation as established fact.
- Make the script suitable for voiceover.
"""
  

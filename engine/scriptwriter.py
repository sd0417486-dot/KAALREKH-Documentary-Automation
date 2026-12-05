
import os
import requests


def generate_script(topic, research, language="Hindi", duration="12–15 Minutes"):
    if not topic.strip():
        raise ValueError("Documentary topic is required.")

    if not research.strip():
        raise ValueError("Research content is required.")

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured.")

    word_target = 1800 if duration == "12–15 Minutes" else 2500

    prompt = f"""
You are a professional historical documentary scriptwriter.

Write a complete {language} documentary narration.

TOPIC: {topic}
DURATION: {duration}
TARGET WORDS: Approximately {word_target}

RESEARCH MATERIAL:
{research}

STRUCTURE:
1. Cinematic opening hook
2. Historical background
3. Important discoveries
4. Archaeological evidence
5. Historical interpretations
6. Fact-based explanations
7. Unanswered questions
8. Memorable conclusion

RULES:
- Write natural, engaging narration.
- Never invent historical facts.
- Distinguish evidence from speculation.
- Explain disputed theories fairly.
- Make the script suitable for voiceover.
- Include scene headings and narration.
"""

    url = (
        "https://generativelanguage.googleapis.com/v1beta/"
        "models/gemini-2.5-flash:generateContent"
    )

    try:
        response = requests.post(
            url,
            params={"key": api_key},
            json={
                "contents": [
                    {"parts": [{"text": prompt}]}
                ]
            },
            timeout=120
        )

        response.raise_for_status()
        data = response.json()

        script = data["candidates"][0]["content"]["parts"][0]["text"]

        return {
            "success": True,
            "script": script
        }

    except (requests.RequestException, KeyError, IndexError) as error:
        return {
            "success": False,
            "message": str(error)
        }
        

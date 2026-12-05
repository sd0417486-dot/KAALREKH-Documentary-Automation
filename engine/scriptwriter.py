import os
import requests


API_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.8-flash"


def generate_script(
    topic,
    research,
    language="Hindi",
    duration="12–15 Minutes"
):
    if not topic or not topic.strip():
        return {
            "success": False,
            "message": "Documentary topic is required."
        }

    if not research or not research.strip():
        return {
            "success": False,
            "message": "Research content is required."
        }

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return {
            "success": False,
            "message": "GEMINI_API_KEY is not configured."
        }

    word_target = 1800 if duration == "12–15 Minutes" else 2500

    prompt = f"""
You are a professional historical documentary scriptwriter.

Write a complete, engaging documentary narration in {language}.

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
- Do not invent quotations or sources.
- Maintain a documentary storytelling style.
"""

    headers = {
        "x-goog-api-key": api_key,
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "input": prompt
    }

    try:
        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=180
        )

        if not response.ok:
            try:
                error_data = response.json()
                message = error_data.get(
                    "error", {}
                ).get("message", "Unknown API error")
            except ValueError:
                message = "Google API returned an unreadable error."

            return {
                "success": False,
                "message": f"Gemini API Error ({response.status_code}): {message}"
            }

        data = response.json()
        script = data.get("output_text", "")

        if not script:
            interaction = data.get("interaction", data)
            steps = interaction.get("steps", [])
            text_parts = []

            for step in steps:
                if step.get("type") == "model_output":
                    for part in step.get("content", []):
                        if part.get("type") == "text":
                            text_parts.append(part.get("text", ""))

            script = "\n".join(text_parts).strip()

        if not script:
            return {
                "success": False,
                "message": "Gemini returned an empty script."
            }

        return {
            "success": True,
            "script": script
        }

    except requests.Timeout:
        return {
            "success": False,
            "message": "Script generation timed out. Please try again."
        }

    except requests.RequestException:
        return {
            "success": False,
            "message": "Could not connect to Gemini API."
        }

    except (ValueError, KeyError, TypeError):
        return {
            "success": False,
            "message": "Gemini returned an unexpected response format."
        }
        

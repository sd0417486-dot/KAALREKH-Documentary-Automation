
import os
import requests


API_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.8-flash"


def research_topic(topic):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return {
            "success": False,
            "message": "GEMINI_API_KEY is not configured in Streamlit Secrets."
        }

    if not topic or not topic.strip():
        return {
            "success": False,
            "message": "Please enter a documentary topic."
        }

    prompt = f"""
You are a historical documentary research assistant.

Research this topic in Hindi:
{topic.strip()}

Prepare a detailed research report containing:

1. Historical background
2. Important dates and timelines
3. Archaeological evidence
4. Major discoveries
5. Established historical facts
6. Debated theories and uncertainties
7. Important historians and researchers
8. Reliable sources that can be independently checked

IMPORTANT RULES:
- Never invent facts, quotations or sources.
- Clearly distinguish established evidence from theories.
- Mention uncertainty wherever evidence is incomplete.
- Do not present speculation as historical fact.
- Write in clear, detailed Hindi.
- Organize the report with headings.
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
                error_message = error_data.get(
                    "error", {}
                ).get("message", "Unknown API error")
            except ValueError:
                error_message = "Google API returned an unreadable error."

            return {
                "success": False,
                "message": (
                    f"Gemini API Error ({response.status_code}): "
                    f"{error_message}"
                )
            }

        data = response.json()

        research = data.get("output_text", "")

        if not research:
            interaction = data.get("interaction", data)
            steps = interaction.get("steps", [])

            text_parts = []

            for step in steps:
                if step.get("type") == "model_output":
                    for part in step.get("content", []):
                        if part.get("type") == "text":
                            text_parts.append(part.get("text", ""))

            research = "\n".join(text_parts).strip()

        if not research:
            return {
                "success": False,
                "message": "Gemini returned an empty research response."
            }

        return {
            "success": True,
            "research": research
        }

    except requests.Timeout:
        return {
            "success": False,
            "message": "Gemini request timed out. Please try again."
        }

    except requests.RequestException:
        return {
            "success": False,
            "message": "Could not connect to the Gemini API. Please try again."
        }

    except (ValueError, KeyError, TypeError):
        return {
            "success": False,
            "message": "Gemini returned an unexpected response format."
        }
        

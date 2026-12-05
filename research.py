import os
import requests


def research_topic(topic):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return {
            "success": False,
            "message": "GEMINI_API_KEY is not configured."
        }

    url = (
        "https://generativelanguage.googleapis.com/v1beta/"
        "models/gemini-2.5-flash:generateContent"
        f"?key={api_key}"
    )

    prompt = f"""
    Research the historical documentary topic: {topic}

    Provide:
    1. Historical background
    2. Important dates and events
    3. Archaeological evidence
    4. Major discoveries
    5. Established facts
    6. Debated theories and uncertainties
    7. Reliable sources for verification

    Never invent facts or citations.
    Clearly distinguish evidence from speculation.
    Write in Hindi.
    """

    try:
        response = requests.post(
            url,
            json={
                "contents": [
                    {
                        "parts": [
                            {"text": prompt}
                        ]
                    }
                ]
            },
            timeout=90
        )

        response.raise_for_status()
        data = response.json()

        result = data["candidates"][0]["content"]["parts"][0]["text"]

        return {
            "success": True,
            "research": result
        }

    except (requests.RequestException, KeyError, IndexError) as error:
        return {
            "success": False,
            "message": f"Research failed: {error}"
        }

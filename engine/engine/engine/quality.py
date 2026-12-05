def check_project(topic, brief):
    checks = {
        "topic_present": bool(topic and topic.strip()),
        "brief_present": bool(brief and brief.strip()),
        "language_defined": "LANGUAGE:" in brief,
        "duration_defined": "DURATION:" in brief,
        "research_planned": "research" in brief.lower(),
        "fact_check_planned": "cross-check" in brief.lower(),
        "voiceover_planned": "voiceover" in brief.lower(),
        "editing_planned": "edit video" in brief.lower(),
        "final_export_planned": "1080p" in brief.lower(),
    }

    return {
        "passed": all(checks.values()),
        "checks": checks,
        "total_checks": len(checks),
        "passed_checks": sum(checks.values()),
    }

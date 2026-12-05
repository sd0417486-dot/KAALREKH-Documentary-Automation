WORKFLOW_STAGES = [
    "Research", "Fact Checking", "Script Writing", "Voiceover",
    "Visual Production", "Editing", "Subtitles", "Quality Check", "Final Export"
]

def get_workflow():
    return [{"step": i + 1, "name": name, "status": "Not Started"}
            for i, name in enumerate(WORKFLOW_STAGES)]

def update_stage(workflow, stage_name, status):
    allowed = {"Not Started", "In Progress", "Completed", "Blocked"}
    if status not in allowed:
        raise ValueError("Invalid workflow status.")
    for stage in workflow:
        if stage["name"] == stage_name:
            stage["status"] = status
            return workflow
    raise ValueError("Workflow stage not found.")

from agent_types import ToolSpec, ToolInput, ToolOutput


def _run_meeting_prep(input_data: ToolInput) -> ToolOutput:
    return {
        "meeting_type": input_data.get("meeting_type", "stakeholder sync"),
        "agenda": [
            "Confirm product vision and business outcomes",
            "Review market research findings",
            "Agree next milestones and blockers"
        ],
        "actions": [
            "Collect executive feedback before the next sprint",
            "Share the draft roadmap with engineering and design leads"
        ]
    }

MeetingPrepTool = ToolSpec(
    id="meeting-prep",
    name="Meeting Prep",
    description="Generates stakeholder agendas, decision logs, and alignment notes for product meetings.",
    run=_run_meeting_prep
)

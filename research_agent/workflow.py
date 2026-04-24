from langgraph.graph import StateGraph, END
from research_agent.state import ResearchState
from research_agent.agents import (
    planner_agent,
    researcher_agent,
    synthesizer_agent,
    critic_agent,
    writer_agent,
)
from research_agent.config import MAX_CRITIC_ITERATIONS


def should_continue(state: dict) -> str:
    """Decide whether to loop back for more research or finalize."""

    critique = state.get("critique", {})
    iteration = state.get("iteration", 0)

    # safer default (don't prematurely stop)
    is_complete = critique.get("is_complete", False)

    # consider BOTH gaps and follow-ups
    has_work = (
        len(critique.get("gaps", [])) > 0 or
        len(critique.get("follow_up_questions", [])) > 0
    )

    print(f"   Iteration: {iteration}, Complete: {is_complete}, Work: {has_work}")

    # loop condition
    if not is_complete and has_work and iteration <= MAX_CRITIC_ITERATIONS:
        print(f"⟳ Gaps found, continuing research (iteration {iteration})")
        return "research_more"

    print("✓ Research complete, writing report")
    return "write"


def build_workflow():
    """Build the LangGraph workflow."""

    graph = StateGraph(ResearchState)

    # -------------------- NODES --------------------
    graph.add_node("planner", planner_agent)
    graph.add_node("researcher", researcher_agent)
    graph.add_node("synthesizer", synthesizer_agent)
    graph.add_node("critic", critic_agent)
    graph.add_node("writer", writer_agent)

    # -------------------- FLOW --------------------
    graph.set_entry_point("planner")

    graph.add_edge("planner", "researcher")
    graph.add_edge("researcher", "synthesizer")
    graph.add_edge("synthesizer", "critic")

    # 🔁 Loop control
    graph.add_conditional_edges(
        "critic",
        should_continue,
        {
            "research_more": "researcher",
            "write": "writer",
        },
    )

    graph.add_edge("writer", END)

    return graph.compile()

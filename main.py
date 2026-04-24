import os
from research_agent.workflow import build_workflow


def run_research(query: str) -> str:
    """Run the full research pipeline."""
    print(f"\n{'='*60}")
    print(f"Research Query: {query}")
    print(f"{'='*60}\n")

    workflow = build_workflow()

    initial_state = {
        "query": query,
        "sub_questions": [],
        "sources": [],
        "synthesis": "",
        "critique": {},
        "iteration": 0,
        "final_report": "",
    }

    final_state = workflow.invoke(initial_state, config={"recursion_limit": 50})

    print("\n" + "=" * 60)
    print("FINAL REPORT")
    print("=" * 60)
    print(final_state["final_report"])

    # Save report to outputs/ folder
    os.makedirs("outputs", exist_ok=True)
    output_path = os.path.join("outputs", "report.md")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(final_state["final_report"])
    print(f"\n✓ Report saved to {output_path}")

    return final_state["final_report"]


if __name__ == "__main__":
    query = input("Enter research query: ").strip()
    if query:
        run_research(query)
    else:
        print("No query provided.")
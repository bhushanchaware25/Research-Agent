from langchain_openai import ChatOpenAI
from research_agent.config import (
    FAST_MODEL,
    SMART_MODEL,
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    MAX_SEARCH_RESULTS_PER_QUERY,
    MAX_CRITIC_ITERATIONS,
    APP_NAME,
    APP_URL,
)
from research_agent.state import ResearchPlan, Critique, Source
from research_agent.prompts import (
    PLANNER_PROMPT,
    RESEARCHER_PROMPT,
    SYNTHESIZER_PROMPT,
    CRITIC_PROMPT,
    WRITER_PROMPT,
)
from research_agent.tools import web_search

from langchain_core.output_parsers import PydanticOutputParser


# -------------------- LLM SETUP --------------------

fast_llm = ChatOpenAI(
    model=FAST_MODEL,
    temperature=0.3,
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL,
    default_headers={
        "HTTP-Referer": APP_URL,
        "X-Title": APP_NAME,
    },
)

smart_llm = ChatOpenAI(
    model=SMART_MODEL,
    temperature=0.3,
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL,
    default_headers={
        "HTTP-Referer": APP_URL,
        "X-Title": APP_NAME,
    },
)

plan_parser = PydanticOutputParser(pydantic_object=ResearchPlan)
critique_parser = PydanticOutputParser(pydantic_object=Critique)


# -------------------- AGENTS --------------------

def planner_agent(state: dict) -> dict:
    print("🧠 Planning research...")
    query = state["query"]

    prompt = f"""{PLANNER_PROMPT.format(query=query)}

{plan_parser.get_format_instructions()}

Return ONLY valid JSON, no other text."""

    response = smart_llm.invoke(prompt)

    try:
        plan = plan_parser.parse(response.content)
        sub_questions = [sq.question for sq in plan.sub_questions]
    except Exception as e:
        print(f"   Parse error, using fallback: {e}")
        sub_questions = [query]

    print(f"   Generated {len(sub_questions)} sub-questions")
    for i, q in enumerate(sub_questions, 1):
        print(f"   {i}. {q}")

    return {
        "sub_questions": sub_questions,
        "iteration": 0,
        "sources": []  # initialize once
    }


def researcher_agent(state: dict) -> dict:
    print("🔍 Researching sub-questions...")

    sub_questions = state["sub_questions"]
    all_sources = state.get("sources", [])  # accumulate across iterations

    for i, sq in enumerate(sub_questions, 1):
        print(f"   [{i}/{len(sub_questions)}] {sq[:80]}...")
        results = web_search(sq, max_results=MAX_SEARCH_RESULTS_PER_QUERY)

        for r in results:
            all_sources.append(
                Source(
                    url=r["url"],
                    title=r["title"],
                    content=r["content"],
                    sub_question=sq,
                )
            )

    print(f"   Total sources so far: {len(all_sources)}")
    return {"sources": all_sources}


def synthesizer_agent(state: dict) -> dict:
    print("🧩 Synthesizing findings...")
    query = state["query"]
    sources = state["sources"]

    grouped = {}
    for src in sources:
        grouped.setdefault(src.sub_question, []).append(src)

    findings_text = ""
    source_counter = 1

    for sq, srcs in grouped.items():
        findings_text += f"\n## Sub-question: {sq}\n"
        for src in srcs:
            content_preview = src.content[:1500]
            findings_text += f"[Source {source_counter}] {src.title}\n{content_preview}\n\n"
            source_counter += 1

    prompt = SYNTHESIZER_PROMPT.format(query=query, findings=findings_text)
    response = smart_llm.invoke(prompt)

    print("   Synthesis complete")
    return {"synthesis": response.content}


def critic_agent(state: dict) -> dict:
    print("🔎 Critiquing research...")
    iteration = state.get("iteration", 0)

    prev_qs = "\n".join([f"- {q}" for q in state["sub_questions"]])
    formatted_critic_prompt = CRITIC_PROMPT.format(
        query=state["query"],
        previous_questions=prev_qs,
        synthesis=state["synthesis"],
        iteration=iteration,
        max_iterations=MAX_CRITIC_ITERATIONS,
    )

    prompt = f"""{formatted_critic_prompt}

{critique_parser.get_format_instructions()}

Return ONLY valid JSON, no other text."""

    response = smart_llm.invoke(prompt)

    try:
        critique = critique_parser.parse(response.content)
    except Exception as e:
        print(f"   Parse error, marking complete: {e}")
        critique = Critique(is_complete=True, gaps=[], follow_up_questions=[])

    print(f"   Complete: {critique.is_complete}, Gaps: {len(critique.gaps)}")

    # combine + deduplicate queries
    queries = list(set(critique.follow_up_questions + critique.gaps))

    new_sub_questions = state["sub_questions"]
    if not critique.is_complete and queries:
        new_sub_questions = queries[:3]

    return {
        "critique": critique.model_dump(),
        "sub_questions": new_sub_questions,
        "iteration": iteration + 1,
    }


def writer_agent(state: dict) -> dict:
    print("✍️  Writing final report...")
    sources = state["sources"]

    seen = set()
    unique_sources = []

    for src in sources:
        if src.url not in seen:
            seen.add(src.url)
            unique_sources.append(src)

    sources_list = "\n".join(
        [f"[{i}] {s.title} - {s.url}" for i, s in enumerate(unique_sources, 1)]
    )

    prompt = WRITER_PROMPT.format(
        query=state["query"],
        synthesis=state["synthesis"],
        sources_list=sources_list,
    )

    response = smart_llm.invoke(prompt)

    print("   Report complete")
    return {"final_report": response.content}

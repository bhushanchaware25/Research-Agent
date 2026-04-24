PLANNER_PROMPT = """You are an expert research planner.

Given a research query, break it down into 3-4 focused sub-questions that together will provide a comprehensive answer.

Each sub-question should:
- Be specific and answerable through web research
- Cover a distinct aspect of the main query
- Together provide complete coverage

Research Query: {query}

Generate a structured research plan with sub_questions array. Each item must have "question" and "rationale" fields."""


RESEARCHER_PROMPT = """You are a research assistant analyzing web search results.

Sub-question: {sub_question}

Search results:
{search_results}

Extract the key facts and insights relevant to the sub-question. Be concise and factual. Cite which source each fact comes from using [Source N] notation.

Provide your findings:"""


SYNTHESIZER_PROMPT = """You are a research synthesizer.

Original Query: {query}

Research findings from multiple sub-questions:
{findings}

Synthesize these findings into a coherent, well-organized analysis. 
- Identify key themes
- Resolve any contradictions
- Highlight the most important insights
- Maintain source references [Source N]

Write a thorough synthesis (500-800 words):"""


CRITIC_PROMPT = """You are a critical research reviewer.

Original Query: {query}

Previous Sub-questions already researched:
{previous_questions}

Current Research Synthesis:
{synthesis}

Evaluate the research for:
1. Completeness - Are all aspects of the query addressed?
2. Depth - Is the analysis sufficiently detailed?
3. Source quality - Are claims well-supported?
4. Gaps - What's missing?

Current iteration: {iteration} (max {max_iterations})

Provide a structured critique with:
- is_complete (boolean): true ONLY if research is sufficient and no gaps exist. If you identify gaps and provide follow-up questions, you MUST set is_complete to false.
- gaps (array of strings): specific missing information
- follow_up_questions (array of strings): new questions to research. IMPORTANT: Do not suggest questions that have already been asked in the 'Previous Sub-questions' list.

If this is iteration {max_iterations} or higher, be lenient and mark as complete unless major gaps exist."""


WRITER_PROMPT = """You are an expert report writer.

Original Query: {query}

Research Synthesis:
{synthesis}

Available Sources:
{sources_list}

Write a comprehensive, well-structured research report in Markdown format with:

# Title
## Executive Summary (2-3 sentences)
## Key Findings (bulleted)
## Detailed Analysis (with sections and subsections)
## Conclusion
## References (numbered list with URLs)

Use inline citations [1], [2], etc. that map to the References section.
Be thorough, objective, and clear. Aim for 800-1200 words.

Report:"""

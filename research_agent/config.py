import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# OpenRouter base URL
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# Free open-source models via OpenRouter
# Fast model: for extraction, simple tasks
FAST_MODEL = "openrouter/auto"

# Smart model: for planning, synthesis, writing (needs strong reasoning)
SMART_MODEL = "openrouter/auto"

# Alternative free models you can swap in:
# "google/gemini-2.0-flash-exp:free"
# "qwen/qwen-2.5-72b-instruct:free"
# "meta-llama/llama-3.1-405b-instruct:free"
# "microsoft/phi-3-medium-128k-instruct:free"

# Research configuration
MAX_SUB_QUESTIONS = 4          # Max sub-questions the planner generates
MAX_SEARCH_RESULTS_PER_QUERY = 3
MAX_CRITIC_ITERATIONS = 1      # Max rounds of gap-filling research

# OpenRouter headers (for rankings/analytics)
APP_NAME = "Autonomous Research Agent"
APP_URL = "http://localhost:8501"

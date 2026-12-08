from langchain_groq import ChatGroq
from config import *


planner_llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=GROQ_API_KEY_1,
    temperature=0,
    max_retries=5
)

react_llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=GROQ_API_KEY_2,
    temperature=0,
    max_retries=5
)

generator_llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=GROQ_API_KEY_3,
    temperature=0,
    max_retries=5
)

evaluator_llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=GROQ_API_KEY_4,
    temperature=0,
    max_retries=5
)

summary_llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=GROQ_API_KEY_5,
    temperature=0,
    max_retries=5
)
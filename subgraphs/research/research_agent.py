from langchain.agents import create_agent

from llms.llm_clients import react_llm
from prompts.research_agent_prompt import RESEARCH_AGENT_PROMPT
from tools.tool_registry import TOOLS
from subgraphs.research.state import ResearchState

AGENTS = {
    domain: create_agent(
        model=react_llm,
        tools=tools,
        system_prompt=RESEARCH_AGENT_PROMPT,
    )
    for domain, tools in TOOLS.items()
}


def research_agent_node(state: ResearchState):
    result = AGENTS[state["domain"]].invoke(
        {"messages": [{"role": "user", "content": state["query"]}]}
    )

    tool_text = "\n\n".join(
        str(message.content)
        for message in result["messages"]
        if message.type == "tool"
    )

    content = tool_text or "No tool results were returned."

    return {
        "documents": [
            {
                "domain": state["domain"],
                "query": state["query"],
                "content": content,
            }
        ],
        "node_trace": [
            {
                "node": "research_agent",
                "domain": state["domain"],
            }
        ],
    }
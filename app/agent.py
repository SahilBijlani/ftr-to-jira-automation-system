from langchain_community.chat_models import ChatOllama
from langchain.agents import create_react_agent, AgentExecutor
from langchain.prompts import PromptTemplate
from app.tools import fetch_latest_ftr, create_jira_story
from app.config import OLLAMA_MODEL


# ---------------------------
# LLM (Mistral via Ollama)
# ---------------------------
llm = ChatOllama(
    model=OLLAMA_MODEL,
    temperature=0
)


# ---------------------------
# Tools
# ---------------------------
tools = [fetch_latest_ftr, create_jira_story]


# ---------------------------
# User PROMPT
# ---------------------------
REACT_PROMPT = PromptTemplate.from_template(
    """
You are an autonomous Agile Product Manager AI.

You have access to the following tools:
{tools}

You MUST follow ReAct format EXACTLY.

RULES:
- Use ONLY these tool names: {tool_names}
- Action Input MUST be valid JSON
- Create ONE Jira story per requirement
- Do NOT create duplicate or semantically equivalent stories
- Merge closely related requirements into one story if needed
- Story points must be one of: 1, 2, 3, 5, 8
- DO NOT explain outside ReAct format

FORMAT:

Thought: your reasoning
Action: one of [{tool_names}]
Action Input: JSON ONLY
Observation: tool output

(repeat Thought/Action/Observation)

Thought: I am done
Final Answer: summary

Question:
{input}

{agent_scratchpad}
"""
)


# ---------------------------
# Create Agent
# ---------------------------
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=REACT_PROMPT
)


# ---------------------------
# Executor
# ---------------------------
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=10,         
    early_stopping_method="force"
)


# ---------------------------
# User prompt
# ---------------------------
def run_agent():
    return agent_executor.invoke(
        {
            "input": (
                "Fetch the latest FTR from Confluence, "
                "extract each requirement, "
                "and create a separate Jira story for every requirement."
            )
        }
    )

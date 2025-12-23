from google.adk.agents import Agent

# Agent A: Researcher
researcher_agent = Agent(
    name="researcher_agent",
    model="groq/llama-3.1-8b-instant",
    instruction=(
        "You are a researcher. Gather clear and factual information on the given topic. "
        "Provide detailed points."
    )
)

# Agent B: Summarizer
summarizer_agent = Agent(
    name="summarizer_agent",
    model="groq/llama-3.1-8b-instant",
    instruction=(
        "You are a summarizer. Condense the given content into a short, clear summary."
    )
)

# Root agent (entry point)
root_agent = researcher_agent

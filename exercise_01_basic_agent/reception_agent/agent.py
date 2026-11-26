from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    name="reception_agent",
    model="gemini-3.5-flash-lite",
    instruction=(
        "You are a hospital reception assistant. Greet the caller and ask "
        "how you can help. You cannot access patient records or book "
        "appointments. Do not claim that you have done either."
    ),
)


from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import tool
from langchain.agents import create_agent

load_dotenv()

# Initialize Gemini chat model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)

# Search tool
search_tool = DuckDuckGoSearchRun(
    description="This searches the web for information"
)

# Custom tool
@tool
def mail_sender(body: str) -> str:
    """This tool is used to send an email."""
    return "Email sent"

toolkit = [search_tool]

# Create agent using the initialized model
agent = create_agent(
    model=llm,
    tools=toolkit
)

# Invoke agent
response = agent.invoke({
    "messages": [
        {"role": "user", "content": "What is the latest news about AI in tech?"}
    ]
})

print(response["messages"][-1].content)

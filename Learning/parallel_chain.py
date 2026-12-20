
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnableParallel
import os
from dotenv import load_dotenv

load_dotenv()

if os.environ.get("GOOGLE_API_KEY") is None:
    raise ValueError("Please set the GOOGLE_API_KEY environment variable.")
else:
    # Initialize the Gemini model
    print("Dude GOOGLE_GENAI_API_KEY is set. Initializing the Gemini model...")
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0,
    )

# Task -1
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a movie summarizer"),
    ("human", "Please summarize the movie in brief : {input}")
])

# Task -2
str_parser = StrOutputParser()

# Task dictionary
def Dictionary_maker(text: str) -> dict:
    return {"text": text}

Dictionary_maker_runnable = RunnableLambda(Dictionary_maker)

# Chain - 1
linkdIn_prompt = ChatPromptTemplate.from_messages([
    ('system', 'you are a linkedIn post generator'),
    ('human', 'create a post for the following text for linkedin :{text}')
])

# Chain - 2
Instagram_prompt = ChatPromptTemplate.from_messages([
    ('system', 'you are a Instagram post generator'),
    ('human', 'create a post for the following text for instagram: {text}')
])

movie_input = input("Enter a movie name: ")

# LinkedIn chain
chain_linkedIn = (
    linkdIn_prompt
    | llm
    | str_parser
)

# Instagram function
def Instagram(data: dict):
    text = data["text"]
    chain2 = Instagram_prompt | llm | str_parser
    return chain2.invoke({"text": text})

Instagram_runnable = RunnableLambda(Instagram)

# Final chain
finalchain = (
    prompt_template
    | llm
    | str_parser
    | Dictionary_maker_runnable
    | RunnableParallel(
        branches={
            "linkedIn": chain_linkedIn,
            "instagram": Instagram_runnable
        }
    )
)

result = finalchain.invoke({"input": movie_input})

print("\n" + "=" * 60)
print("           LINKEDIN POST")
print("=" * 60)
print(result["branches"]["linkedIn"])

print("\n" + "=" * 60)
print("           INSTAGRAM POST")
print("=" * 60)
print(result["branches"]["instagram"])

print("\n" + "=" * 60)

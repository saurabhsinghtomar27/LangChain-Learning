from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()
# Initialize the Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0,
)
question = input("Enter your prompt: ")
# Task 1
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant "),
    ("user", "{question}")
])
# Task 2
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0,
)
# Task 3
from langchain_core.output_parsers import StrOutputParser
str_parser = StrOutputParser()

# Task - 4
from langchain_core.runnables import RunnableLambda

def dictionary_maker(text: str) -> dict:
    return {"text": text}

dict_maker_runnable = RunnableLambda(dictionary_maker)

# TASK - 5
prompt_post= ChatPromptTemplate.from_messages([
    ("system", "You are a social media post generator "),
    ("user", "create a post for the following topic: {text} in a concise and engaging manner. Use slang and make it appealing to a gen-z audience.")
]
)

# Task - 6
str_parser = StrOutputParser()

chain=prompt_template| llm| str_parser | dict_maker_runnable | prompt_post | llm | str_parser

print(chain.invoke({"question": question}))

# Parrallel Chain

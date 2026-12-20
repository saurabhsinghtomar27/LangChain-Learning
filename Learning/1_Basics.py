from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage,AIMessage
from langchain_core.prompts import PromptTemplate,ChatPromptTemplate
from pydantic import BaseModel, Field
load_dotenv()

# Initialize the Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0,
)

question = input("Enter your prompt: ")
# Add to conversation history
messages = [
    SystemMessage("You are a gen-z assistant"),
    HumanMessage(question)
]
#response = llm.invoke(messages).content
# Dyanamic Prompt Template
dynamic_prompt = PromptTemplate.from_template(
    "You are a gen-z assistant. Answer the following question: {question}")

prompt=dynamic_prompt.invoke({"question": question})
#print(llm.invoke(prompt))
# set the tone of the assistant to be gen-z and use slang
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a gen-z assistant "),
    ("user", "{question} return the result in key-value pair format with the key as 'answer' and the value as the answer to the question. Use slang and be concise."),
])
prompt = prompt_template.invoke({"question": question})
#print(prompt.messages)
#print(llm.invoke(prompt).content)
# Define a Pydantic for data validation and serialization and scema generation
class QuestionAnswer(BaseModel):
    answer: str = Field(description="The answer to the question in slang and concise format.")

llm_str_output=llm.with_structured_output(QuestionAnswer)
#result=llm_str_output.invoke(prompt)
#print(result.answer)

# chains
from langchain_core.output_parsers import StrOutputParser
#task - 1
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant "),
    ("user", "{question}")
])
# Task -2 [LLM]
str_parser = StrOutputParser()

## Chain Invocation
chain =prompt_template | llm | str_parser

#print(chain.invoke({"question": question}))
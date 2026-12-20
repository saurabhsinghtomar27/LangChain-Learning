from langchain_community.utilities.sql_database import SQLDatabase
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()

llm=ChatGoogleGenerativeAI(
     model="gemini-3.5-flash-lite",
    temperature=0,
)
sql_db = SQLDatabase.from_uri("sqlite:///salesDB/sale.db")

# print("Database connected:", sql_db.dialect)
# print("Available tables:", sql_db.get_usable_table_names())
# print("Database sample:", sql_db.get_table_info())
toolkit=SQLDatabaseToolkit(db=sql_db,llm=llm)

agent=create_agent(
    model=llm,tools=toolkit.get_tools()
)
response=agent.invoke(
    {
        "messages":[{"role":"user","content":"How many laptop we had sell and what is total amount we had earn from laptop"}]
    }
)
print(response["messages"][-1].content[0]["text"])



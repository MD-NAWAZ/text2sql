from pathlib import Path
from langchain.chains import LLMChain
from langchain_core.prompts import ChatPromptTemplate
from langchain.llms import HuggingFaceHub
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from config import GROQ_API_KEY
from config import LLM_MODEL, HUGGINGFACE_HUB_API_TOKEN

def get_llm():
    llm = ChatGroq(api_key=GROQ_API_KEY,model="llama-3.1-8b-instant",temperature=0)
    return llm

prompt_text = """
You are a SQL-generation assistant.

REQUIREMENTS (MUST follow EXACTLY):
Return ONLY the SQL query and NOTHING else (no explanation, no commentary, no markdown, no backticks).
Provide the SQL in a SINGLE LINE with NO NEWLINES.
The SQL must be a single SELECT statement only.
Do NOT include semicolons `;` or multiple statements.
Use only the tables and columns present in the schema snippet below.
If you cannot produce a valid SQL SELECT using the schema and the user's question, return exactly:
NOT_ABLE_TO_CREATE_SQL

Schema:
{schema}

Optional context (do not invent schema): {rag_context}

User question:
{user_input}

SQL Query:

"""



def generate_sql(schema, user_input, rag_context):
    # prompt_text = prompt.format(schema=schema,user_input=user_input,rag_context=rag_context)
    prompt = ChatPromptTemplate.from_messages(
    [
        ("user",prompt_text)
    ]
    )
    llm = get_llm()
    
    chain = prompt | llm | StrOutputParser()
    
    response = chain.invoke({"schema":schema,"user_input":user_input,"rag_context":rag_context})
    print(response)
    
    response = response.strip().replace("\n", " ")
    
    if response.upper().strip() in ("UNABLE_TO_ANSWER", "UNABLE TO ANSWER", "CANNOT_ANSWER", "UNABLE_TO_GENERATE_SQL"):
        return "NOT_ABLE_TO_CREATE_SQL"
    return response


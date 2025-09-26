import os
from dotenv import load_dotenv
from langchain.chains import RetrievalQA
from langchain.docstore.document import Document

# ✅ Updated imports
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq  # Groq LLM

# Import the query router
from .query_router import route_query

# ✅ Explicitly load .env from project root
env_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.env"))
load_dotenv(dotenv_path=env_path)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if GROQ_API_KEY:
    print("✅ GROQ_API_KEY loaded successfully.")
else:
    print("❌ GROQ_API_KEY not found. Please set it in your .env file or environment.")

# ✅ Step 1: Build docs from your KPIs
def build_docs():
    return [
        Document(page_content="Monthly cost by service gives total spend per service for a given month."),
        Document(page_content="Six-month trend shows total cloud cost across 6 months."),
        Document(page_content="Top cost drivers shows the top N resources contributing most to spend."),
        Document(page_content="Use /kpi/monthly-cost?month=YYYY-MM to get service-level cost for a month."),
        Document(page_content="Use /kpi/trend to get the last six months of total cloud spend."),
        Document(page_content="Use /kpi/top-drivers?month=YYYY-MM&n=5 to get top cost-driving resources."),
        Document(page_content="FinOps Copilot helps analyze cloud billing data and optimize resource usage.")
    ]

# ✅ Step 2: Create retriever (using HuggingFace embeddings)
def create_retriever():
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(build_docs(), embeddings)
    return vectorstore.as_retriever()

# ✅ Step 3: Build QA chain safely with Groq
def build_qa():
    if not GROQ_API_KEY:
        return None
    try:
        retriever = create_retriever()
        llm = ChatGroq(
            model="llama-3.1-8b-instant",  # or "mixtral-8x7b-32768"
            temperature=0,
            api_key=GROQ_API_KEY
        )
        print("✅ QA chain initialized with Groq.")
        return RetrievalQA.from_chain_type(llm=llm, retriever=retriever, chain_type="stuff")
    except Exception as e:
        print(f"❌ Error initializing QA chain: {e}")
        return None

# ✅ Step 4: Initialize QA chain
qa_chain = build_qa()

# ✅ Step 5: Hybrid Answer wrapper
def answer_question(query: str):
    # First try routing to KPI functions
    routed = route_query(query)
    if isinstance(routed, dict) and "error" not in routed and "info" not in routed:
        return routed  # return structured KPI data

    # Otherwise, fall back to AI text
    if not qa_chain:
        return {"error": "❌ QA system is not available. Please check your API key and setup."}
    try:
        return {"answer": qa_chain.run(query)}
    except Exception as e:
        return {"error": f"❌ Error answering question: {str(e)}"}

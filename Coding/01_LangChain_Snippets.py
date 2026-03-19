# LangChain – Interview-Ready Code Snippets

# --- RAG Chain ---
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Split docs
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
splits = splitter.split_documents(docs)

# Vector store + retriever
vectorstore = Chroma.from_documents(splits, embedding)
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
qa = RetrievalQA.from_chain_type(llm=ChatOpenAI(), retriever=retriever)
result = qa.invoke({"query": "What is X?"})

# --- LCEL (pipe) ---
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
chain = prompt | llm | StrOutputParser()
out = chain.invoke({"topic": "RAG"})

# --- Tool + bind_tools ---
from langchain_core.tools import tool
@tool
def search(query: str) -> str:
    """Search the web."""
    return "results..."
llm_with_tools = llm.bind_tools([search])
response = llm_with_tools.invoke([HumanMessage("latest news")])

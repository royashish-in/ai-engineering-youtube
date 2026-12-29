"""Episode 04 — Agentic RAG with LangChain v1.x.

Video: https://youtu.be/5yzflEQaXY8
"""
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.document_loaders import TextLoader
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()


def build_vector_store(file_paths: list[str]) -> InMemoryVectorStore:
    docs = []
    for path in file_paths:
        loader = TextLoader(path, encoding="utf-8")
        loaded = loader.load()
        for doc in loaded:
            doc.metadata["source"] = path
        docs.extend(loaded)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True,
    )
    chunks = splitter.split_documents(docs)
    embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
    vector_store = InMemoryVectorStore(embeddings)
    vector_store.add_documents(chunks)
    return vector_store


if __name__ == "__main__":
    base = Path(__file__).parent / "docs"
    vector_store = build_vector_store([str(base / "policies.md"), str(base / "pricing.md")])

    @tool
    def search_knowledge_base(query: str, k: int = 4) -> str:
        """Search company policies and pricing docs for relevant passages."""
        results = vector_store.similarity_search(query, k=k)
        if not results:
            return "No relevant passages found."
        formatted = []
        for i, doc in enumerate(results, start=1):
            source = doc.metadata.get("source", "unknown")
            formatted.append(f"[{i}] Source: {source}\n{doc.page_content}")
        return "\n\n---\n\n".join(formatted)

    rag_agent = create_agent(
        model="google_genai:gemini-2.5-flash-lite",
        tools=[search_knowledge_base],
        system_prompt="Answer ONLY from retrieved knowledge. Cite sources inline.",
    )
    res = rag_agent.invoke({
        "messages": [{"role": "user", "content": "What is the refund window?"}]
    })
    print(res["messages"][-1].content_blocks)

"""
Example usage of mineru-rag package
"""

import os
from pathlib import Path
from mineru_rag import MinerUClient, RAGBuilder, LLMClient


def example_online_processing():
    """Example: Process documents using online MinerU API"""
    print("=" * 60)
    print("Example 1: Online MinerU Processing")
    print("=" * 60)
    
    # Initialize client
    client = MinerUClient(api_token=os.environ.get("MINERU_API_TOKEN"))
    
    # Process a single file
    result = client.process_file(
        input_path="document.pdf",
        output_path="./output"
    )
    
    if result.get('success'):
        print(f"✅ Processed: {result.get('md_file')}")
    else:
        print(f"❌ Failed: {result.get('error')}")


def example_local_processing():
    """Example: Process documents using local MinerU vLLM backend"""
    print("=" * 60)
    print("Example 2: Local MinerU Processing")
    print("=" * 60)
    
    # Initialize client for local mode
    # Make sure MinerU vLLM backend is running
    client = MinerUClient(
        use_local=True,
        local_url="http://127.0.0.1:30000"
    )
    
    # Process file
    result = client.process_file(
        input_path="document.pdf",
        output_path="./output"
    )
    
    if result.get('success'):
        print(f"✅ Processed: {result.get('md_file')}")
    else:
        print(f"❌ Failed: {result.get('error')}")


def example_rag_build():
    """Example: Build RAG knowledge base"""
    print("=" * 60)
    print("Example 3: Build RAG Knowledge Base")
    print("=" * 60)
    
    # Initialize RAG builder
    rag = RAGBuilder()
    
    # Build from markdown files
    markdown_files = [
        Path("./output/doc1/full.md"),
        Path("./output/doc2/full.md")
    ]
    
    rag.build_from_files(
        file_paths=markdown_files,
        library_id="my_library"
    )
    
    print("✅ RAG knowledge base built successfully")


def example_rag_query():
    """Example: Query RAG knowledge base with LLM"""
    print("=" * 60)
    print("Example 4: Query RAG Knowledge Base")
    print("=" * 60)
    
    # Initialize LLM client
    llm = LLMClient(
        api_key=os.environ.get("OPENAI_API_KEY"),
        base_url=os.environ.get("OPENAI_BASE_URL"),
        model=os.environ.get("OPENAI_MODEL", "gpt-3.5-turbo")
    )
    
    # Initialize RAG builder
    rag = RAGBuilder()
    rag.load_vector_store(library_id="my_library")
    
    # Query
    question = "What is the main contribution of this paper?"
    rag_result = rag.query(question, k=4)
    answer = llm.query_with_rag(rag_result)
    
    print(f"\n❓ Question: {answer['question']}")
    print(f"\n💡 Answer:\n{answer['answer']}")
    print(f"\n📚 Sources ({answer['num_sources']}):")
    for i, source in enumerate(answer['sources'], 1):
        print(f"  {i}. {source['filename']} (chunk {source['chunk_index']+1})")


def example_complete_workflow():
    """Example: Complete workflow from document processing to RAG query"""
    print("=" * 60)
    print("Example 5: Complete Workflow")
    print("=" * 60)
    
    # Step 1: Process document
    client = MinerUClient(api_token=os.environ.get("MINERU_API_TOKEN"))
    result = client.process_file("paper.pdf", "./output")
    
    if not result.get('success'):
        print(f"❌ Processing failed: {result.get('error')}")
        return
    
    # Step 2: Build RAG knowledge base
    rag = RAGBuilder()
    md_file = Path(result['md_file'])
    rag.build_from_files([md_file], library_id="papers")
    
    # Step 3: Query
    llm = LLMClient(
        api_key=os.environ.get("OPENAI_API_KEY"),
        base_url=os.environ.get("OPENAI_BASE_URL")
    )
    rag.load_vector_store("papers")
    
    question = "What are the key findings?"
    rag_result = rag.query(question, k=4)
    answer = llm.query_with_rag(rag_result)
    
    print(f"\n❓ Question: {answer['question']}")
    print(f"\n💡 Answer:\n{answer['answer']}")


if __name__ == "__main__":
    # Run examples
    # Make sure to set environment variables:
    # - MINERU_API_TOKEN
    # - OPENAI_API_KEY
    # - OPENAI_BASE_URL
    
    print("MinerU RAG Examples")
    print("=" * 60)
    print("\nNote: Make sure to set required environment variables:")
    print("  - MINERU_API_TOKEN (for online processing)")
    print("  - OPENAI_API_KEY (for LLM queries)")
    print("  - OPENAI_BASE_URL (for LLM queries)")
    print("\nUncomment the example you want to run:\n")
    
    # Uncomment to run examples:
    # example_online_processing()
    # example_local_processing()
    # example_rag_build()
    # example_rag_query()
    # example_complete_workflow()


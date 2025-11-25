# Quick Start Guide

## Installation

```bash
# Basic installation
pip install mineru-rag

# With RAG dependencies
pip install mineru-rag[rag]
```

## Usage Examples

### 1. Process Documents with Online MinerU API

```python
from mineru_rag import MinerUClient
import os

# Set your API token
os.environ["MINERU_API_TOKEN"] = "your-token-here"

# Initialize client
client = MinerUClient()

# Process a PDF file
result = client.process_file(
    input_path="document.pdf",
    output_path="./output"
)

if result['success']:
    print(f"✅ Processed: {result['md_file']}")
```

### 2. Process Documents with Local MinerU vLLM Backend

```python
from mineru_rag import MinerUClient

# Initialize for local mode
# Make sure MinerU vLLM backend is running at http://127.0.0.1:30000
client = MinerUClient(
    use_local=True,
    local_url="http://127.0.0.1:30000"
)

# Process file (same API)
result = client.process_file(
    input_path="document.pdf",
    output_path="./output"
)
```

### 3. Build RAG Knowledge Base

```python
from mineru_rag import RAGBuilder
from pathlib import Path

# Initialize RAG builder
rag = RAGBuilder()

# Build from processed markdown files
markdown_files = [
    Path("./output/doc1/full.md"),
    Path("./output/doc2/full.md")
]

rag.build_from_files(
    file_paths=markdown_files,
    library_id="my_library"
)
```

### 4. Query with LLM

```python
from mineru_rag import LLMClient, RAGBuilder
import os

# Set LLM API credentials
os.environ["OPENAI_API_KEY"] = "your-api-key"
os.environ["OPENAI_BASE_URL"] = "http://your-api-server/v1/"

# Initialize clients
llm = LLMClient()
rag = RAGBuilder()
rag.load_vector_store(library_id="my_library")

# Query
rag_result = rag.query("What is the main contribution?", k=4)
answer = llm.query_with_rag(rag_result)

print(answer['answer'])
```

### 5. Complete Workflow

```python
from mineru_rag import MinerUClient, RAGBuilder, LLMClient
from pathlib import Path
import os

# Set credentials
os.environ["MINERU_API_TOKEN"] = "your-mineru-token"
os.environ["OPENAI_API_KEY"] = "your-openai-key"
os.environ["OPENAI_BASE_URL"] = "http://your-api-server/v1/"

# Step 1: Process document
client = MinerUClient()
result = client.process_file("paper.pdf", "./output")

# Step 2: Build RAG
rag = RAGBuilder()
md_file = Path(result['md_file'])
rag.build_from_files([md_file], library_id="papers")

# Step 3: Query
llm = LLMClient()
rag.load_vector_store("papers")
rag_result = rag.query("What are the key findings?", k=4)
answer = llm.query_with_rag(rag_result)

print(answer['answer'])
```

## Command Line Usage

### Process Documents

```bash
# Online mode
mineru-rag process document.pdf -o ./output --api-token your-token

# Local mode
mineru-rag process document.pdf -o ./output --local --local-url http://127.0.0.1:30000
```

### Build RAG Knowledge Base

```bash
mineru-rag build doc1.md doc2.md -l my_library
```

### Query RAG

```bash
mineru-rag query "What is the main contribution?" -l my_library -k 4
```

## Environment Variables

You can set these environment variables instead of passing parameters:

```bash
# MinerU
export MINERU_API_TOKEN="your-token"

# LLM
export OPENAI_API_KEY="your-key"
export OPENAI_BASE_URL="http://your-server/v1/"
export OPENAI_MODEL="gpt-3.5-turbo"
export OPENAI_TEMPERATURE="0.7"
```


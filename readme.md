# Knowledge Assistant - Agentic RAG

## Overview

* Built an Agentic Retrieval-Augmented Generation (Agentic RAG) application using Strands Agents.

* Answers user questions using information from a custom collection of documents.

* Supports multiple document formats such as PDF, Markdown (.md), and Text (.txt).

* Converts document content into vector embeddings and stores them in ChromaDB for semantic search.

* Retrieves the most relevant document chunks based on the user's query.

* Uses a Strands agent to decide when retrieval is needed before generating a response.

* Generates answers only from the retrieved content and includes source citations.

* Handles unknown questions gracefully by informing the user when the required information is not found in the documents.

* Built using a modular, object-oriented design for better readability, maintainability, and future enhancements.

---

# How to Run the Project

## 1. Clone the Repository

```bash
git clone <repository-url>
cd Knowledge_Assistant_Agent
```

## 2. Create a Virtual Environment

```bash
python -m venv .venv
```

## 3. Activate the Virtual Environment

### Windows (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### Windows (Command Prompt)

```cmd
.venv\Scripts\activate.bat
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## 4. Install the Required Dependencies

```bash
pip install -r requirements.txt
```

## 5. Add Your Documents

Place all the documents you want the assistant to learn from inside the `docs/` folder.

Supported file formats:

* `.pdf`
* `.md`
* `.markdown`
* `.txt`

## 6. Configure the Project

Update the `.env` file if you want to change settings such as:

* Embedding model
* Chunk size
* Chunk overlap
* Top-K retrieval
* Chroma collection name

## 7. Build the Vector Database

Run the ingestion pipeline to process the documents and create the vector database.

```bash
python ingestion.py
```

## 8. Start the Knowledge Assistant

```bash
python cli.py
```

## 9. Ask Questions

Example:

```text
Ask a question: What is self-attention?
```

To exit the application, type:

```text
exit
```

or

```text
quit
```

# Process 

# Step 1: Document Loaders

The project supports multiple document formats, allowing different types of files to be added to the `docs/` folder.

**Supported file formats:**

* PDF (`.pdf`)
* Markdown (`.md`)
* Text (`.txt`)

A dedicated loader is implemented for each file type to extract its text content into a common format. This makes the ingestion pipeline modular and allows support for new file types to be added easily in the future.

# Step 2: Document Chunking

After loading the documents, the text is divided into smaller chunks using a custom **TextChunker**.

**Technology Used:** Custom chunking implementation (Character-based chunking)

**Why?**

* Large documents cannot be embedded efficiently as a whole.
* Smaller chunks improve retrieval accuracy.
* Overlapping chunks help preserve context between consecutive chunks.

**Configuration:**

* Chunk Size: `500`
* Chunk Overlap: `100`

Each chunk is stored along with its metadata (such as source file and chunk ID) for accurate retrieval and source citation.

# Step 3: Embedding Generation

After chunking, each text chunk is converted into a numerical vector (embedding) that captures its semantic meaning. These embeddings are later used to perform semantic similarity search instead of traditional keyword matching.

**Technology Used:** `all-MiniLM-L6-v2` (Sentence Transformers)

### Embedding Model Comparison

| Embedding Model                                | Dimensions | Speed | Cost | Best For                                                       |
| ---------------------------------------------- | ---------: | :---: | :--: | -------------------------------------------------------------- |
| **Sentence Transformers (`all-MiniLM-L6-v2`)** |    **384** | ⭐⭐⭐⭐⭐ | Free | Local development, prototypes, small to medium knowledge bases |
| **Amazon Titan Embeddings**                    |   **1024** |  ⭐⭐⭐⭐ | Paid | Enterprise applications on AWS                                 |
| **OpenAI Embedding Models**                    |   **1536** |  ⭐⭐⭐⭐ | Paid | High-quality cloud-based semantic search                       |

### Why `all-MiniLM-L6-v2`?

* Runs completely offline without external APIs.
* Free to use with no usage cost.
* **384-dimensional embeddings** provide a good balance between semantic quality and storage requirements.
* Smaller embedding size results in **faster embedding generation**, **lower memory usage**, and **quicker similarity search** compared to larger embedding models.
* Easy to integrate with Python and ChromaDB.
* Well suited for small and medium-sized knowledge bases.

Each generated embedding is stored along with its corresponding text chunk and metadata in the vector database, enabling efficient semantic retrieval during user queries.


# Step 4: Vector Database

After generating embeddings, they are stored in a **Vector Database** for efficient semantic retrieval.

**Technology Used:** ChromaDB

### Common Vector Databases

| Vector Database | Type                 | Advantages                                                      | Limitations                                                      |
| --------------- | -------------------- | --------------------------------------------------------------- | ---------------------------------------------------------------- |
| **ChromaDB**    | Local                | Free, lightweight, persistent storage, easy Python integration  | Best suited for small and medium-sized applications              |
| **FAISS**       | Local                | Extremely fast similarity search, optimized for large datasets  | Does not store metadata natively; requires additional management |
| **pgvector**    | PostgreSQL Extension | Combines SQL with vector search, ideal for production databases | Requires PostgreSQL setup and management                         |
| **Pinecone**    | Cloud                | Fully managed, scalable, production-ready                       | Paid service and internet dependency                             |

### Why ChromaDB?

* Free and open-source.
* Stores embeddings and metadata persistently.
* Easy to integrate with Python applications.
* Supports efficient **Top-K similarity search**.
* No additional database server is required.
* Well suited for local development and medium-sized knowledge bases.

Each record stored in ChromaDB contains:

* Chunk ID
* Text Chunk
* Embedding Vector
* Metadata (Source File, Chunk ID, etc.)

This allows the application to quickly retrieve the most relevant document chunks based on the semantic similarity of the user's query.


# Step 5: Document Ingestion Pipeline

The ingestion pipeline combines all the previous components into a single workflow. It processes every document in the `docs/` folder and prepares it for semantic retrieval.

### Workflow

```text
Documents
    ↓
Document Loaders
    ↓
Text Chunking
    ↓
Embedding Generation
    ↓
Store Embeddings in ChromaDB
```

### Purpose

* Read all supported documents from the `docs/` folder.
* Split documents into smaller chunks.
* Generate embeddings for every chunk.
* Store embeddings along with metadata in ChromaDB.
* Build a searchable knowledge base for the agent.

The ingestion pipeline is executed using:

```bash
python ingestion.py
```

After successful execution, all document chunks are indexed and ready for semantic retrieval.


# Step 6: Retrieval Pipeline

Once the knowledge base has been created, the application is ready to answer user queries.

When a user asks a question, the following steps are performed:

```text
User Query
      ↓
Generate Query Embedding
      ↓
Semantic Search in ChromaDB
      ↓
Retrieve Top-K Matching Chunks
      ↓
Return Relevant Context
```

### Technology Used

* **Sentence Transformers (`all-MiniLM-L6-v2`)** – Converts the user query into an embedding.
* **ChromaDB** – Performs semantic similarity search to retrieve the most relevant document chunks.

### Why Semantic Search?

Instead of matching exact keywords, semantic search compares the meaning of the user's query with the stored document embeddings. This helps retrieve relevant information even when different words are used.

### Output

The retriever returns:

* Relevant text chunks
* Source file information
* Chunk IDs
* Similarity score (distance)

These retrieved chunks are then passed to the agent to generate a grounded response with proper citations.


# Step 7: Agentic RAG Workflow

Unlike a traditional RAG pipeline where retrieval happens automatically, this project uses a **Strands Agent** that can decide when to use the retrieval tool before generating a response.

The retrieval functionality is exposed as a **tool**, allowing the agent to search the knowledge base whenever additional context is required.

### Workflow

```text
User Question
      ↓
Knowledge Agent
      ↓
Retrieve Context Tool
      ↓
Knowledge Retriever
      ↓
ChromaDB
      ↓
Relevant Chunks
      ↓
Knowledge Agent
      ↓
Grounded Response with Citations
```

### Why use an Agent?

* Decides when retrieval is required.
* Uses the retrieval tool to gather relevant context.
* Generates responses only from the retrieved information.
* Includes source citations in the final answer.
* Responds gracefully when the requested information is not available.

This approach makes the application more reliable by reducing hallucinations and ensuring that answers are grounded in the provided documents.


# Step 8: Command Line Interface (CLI)

A simple Command Line Interface (CLI) is provided to allow users to interact with the Knowledge Assistant.

The CLI continuously accepts user questions, sends them to the Knowledge Agent, and displays grounded answers along with their source citations.

### Workflow

```text
User Question
      ↓
CLI
      ↓
Knowledge Agent
      ↓
Response with Sources
```

### Features

* Interactive question-and-answer interface.
* Supports multiple queries in a single session.
* Displays grounded responses with citations.
* Handles invalid or empty inputs gracefully.
* Allows users to exit using `exit` or `quit`.

### Run the Application

```bash
python cli.py
```

### Example

![question](screenshots/img1.png)
![answer](screenshots/img2.png)

# Improvements
- Throughout the process we encountered different responses based on different prompts. Here's a breakdown to the process of improvement of prompt and answer generation.


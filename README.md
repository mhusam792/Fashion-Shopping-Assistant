# 🛍️ AI Shopping Assistant

An end-to-end AI-powered shopping assistant for fashion e-commerce built with **LangGraph**, **PostgreSQL + pgvector**, **FastAPI**, **Gradio**, and **Docker**.

The assistant understands natural language queries, extracts structured search filters, performs semantic retrieval using vector embeddings, and returns the most relevant products.

---

# Features

- Semantic product search using pgvector
- Natural language understanding with LLMs
- LangGraph tool-calling agent
- FastAPI REST API
- Gradio chat interface
- PostgreSQL + pgvector vector database
- Prefect ETL pipeline
- Automatic embedding generation
- Fully Dockerized

---

# Architecture

```
                User
                  │
                  ▼
            Gradio UI
                  │
                  ▼
             FastAPI API
                  │
                  ▼
          LangGraph Agent
                  │
                  ▼
        Product Search Tool
                  │
                  ▼
     Query Parsing (LLM Structured Output)
                  │
                  ▼
        PGVector Semantic Search
                  │
                  ▼
     PostgreSQL + pgvector Database
```

---

# Tech Stack

| Category | Technologies |
|----------|--------------|
| LLM | Ollama |
| Agent | LangGraph |
| Framework | LangChain |
| Backend | FastAPI |
| Frontend | Gradio |
| Database | PostgreSQL |
| Vector Database | pgvector |
| ORM | SQLModel |
| Embeddings | BAAI/bge-small-en-v1.5 |
| Workflow | Prefect |
| Containerization | Docker & Docker Compose |

---

---

# Project Structure

```
.
├── src
│   ├── api
│   ├── data
│   │   ├── preprocessing
│   │   ├── database
│   │   └── vector_store
│   ├── ecommerce_assistant
│   │   ├── agent
│   │   ├── retrieval
│   │   └── tools
│   └── ui
│
├── dockerfile
├── data
├── config
├── docker-compose.yml
└── README.md
```

---

# Data Pipeline

The `src/data` package is responsible for transforming the raw product dataset into a production-ready vector database that powers semantic product search.

The entire pipeline is built as modular Prefect workflows, making each stage reusable, scalable, and easy to maintain.

```
                 Raw Dataset
                      │
                      ▼
          Data Preprocessing
                      │
                      ▼
          PostgreSQL Database
                      │
                      ▼
          Embedding Generation
                      │
                      ▼
            pgvector Storage
                      │
                      ▼
         Semantic Product Search
```

---

## 1. Data Preprocessing

The preprocessing stage cleans and standardizes the raw product dataset before it is loaded into PostgreSQL.

The pipeline performs several transformations, including:

- Removing empty records.
- Removing duplicate products.
- Converting product SKUs to a consistent format.
- Parsing product image URLs into Python lists.
- Extracting available product sizes.
- Splitting prices into structured fields (`price_value` and `price_type`).
- Generating helper fields used during retrieval.
- Optionally validating product URLs.
- Exporting the cleaned dataset.

This stage ensures the downstream search system works with high-quality and consistent product data.

---

## 2. Database Loading

After preprocessing, the cleaned dataset is inserted into PostgreSQL using SQLModel.

During this stage, the application:

- Creates product records.
- Stores descriptions in structured JSON format.
- Stores image URLs as arrays.
- Normalizes product sizes.
- Filters inactive or invalid products before insertion.

At the end of this step, PostgreSQL contains a fully normalized catalog ready for semantic indexing.

---

## 3. Embedding Generation

Once the catalog is available, the pipeline generates dense vector embeddings for every product.

Each embedding is created from rich product information, including:

- Product name
- Product description
- Product color
- Additional searchable metadata

The project currently uses:

```
BAAI/bge-small-en-v1.5
```

Embeddings are generated in batches to efficiently process large product catalogs.

---

## 4. Vector Storage

The generated embeddings are stored inside PostgreSQL using the **pgvector** extension.

Each product therefore has:

- Structured relational data
- A high-dimensional embedding vector

This enables semantic similarity search directly inside PostgreSQL without requiring an external vector database.

---

## 5. Semantic Retrieval

When a customer submits a natural language query, the retrieval pipeline performs the following steps:

1. Extract structured filters using an LLM.
2. Convert the semantic query into an embedding.
3. Search the pgvector index using cosine similarity.
4. Apply metadata filters such as:
   - Color
   - UK size
   - Global size
   - Price range
5. Return the most relevant products to the LangGraph agent.

For example:

```
User Query
"I want a pink crop top under £30"

        │
        ▼

LLM Filter Extraction

        │
        ▼

Semantic Embedding

        │
        ▼

pgvector Similarity Search

        │
        ▼

Metadata Filtering

        │
        ▼

Relevant Products
```

---

## End-to-End Pipeline

```
               Raw CSV Dataset
                      │
                      ▼
            Data Preprocessing
                      │
                      ▼
            PostgreSQL Database
                      │
                      ▼
          Embedding Generation
                      │
                      ▼
             pgvector Index
                      │
                      ▼
         LangGraph Retrieval Tool
                      │
                      ▼
             AI Shopping Assistant
```

---

# Docker Services

| Service | Description |
|----------|-------------|
| db | PostgreSQL with pgvector |
| pgadmin | Database administration |
| api | FastAPI backend |
| ui | Gradio interface |
| data_preprocessing | ETL pipeline container |

---

# Getting Started

## 1. Clone the repository

```bash
git clone https://github.com/your-name/ecommerce-ai-assistant.git

cd ecommerce-ai-assistant
```

---

## 2. Create environment variables

Create a `.env` file.

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=ecommerce
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

---

## 3. Build Docker images

```bash
docker compose build
```

---

## 4. Start the services

```bash
docker compose up
```

or

```bash
docker compose up -d
```

---

# Services

| URL | Description |
|------|-------------|
| http://localhost:7860 | Gradio UI |
| http://localhost:8000/docs | FastAPI Swagger |
| http://localhost:8080 | pgAdmin |

---

# Data Preprocessing

Run the preprocessing pipeline.

```bash
docker compose run --rm data_preprocessing \
python -m src.data.preprocessing.main \
    --data-file-path data/raw/products.csv \
    --read-data-file-type csv \
    --save-data-file-type sql
```

Optional URL validation:

```bash
--validate-urls
```

---

# Build Embeddings

```bash
docker compose run --rm data_preprocessing \
python -m src.data.vector_store.main \
    --embedding-model BAAI/bge-small-en-v1.5 \
    --device cuda \
    --overwrite
```

---

# API Example

Request

```http
POST /chat
```

```json
{
    "query": "I want a balck t-shirt in UK 16 under £50"
}
```

---

# Example Queries

```
Find black oversized hoodies.

Show me slim-fit jeans under £40.

Find white t-shirts in M.

Search pink crop tops in UK 16.

Compare Adidas Samba and Nike Air Force 1.
```

---

# Workflow

```
User Query
      │
      ▼
LangGraph Agent
      │
      ▼
Tool Calling
      │
      ▼
Structured Filter Extraction
      │
      ▼
Vector Search (pgvector)
      │
      ▼
Relevant Products
      │
      ▼
LLM Response
```

---

# Future Improvements

- Conversation memory
- Product comparison tool
- Hybrid search (BM25 + Vector)
- Reranking
- Multi-agent architecture
- Streaming responses
- Evaluation pipeline
- MLflow model tracking
- Authentication
- Deployment on Kubernetes

---

# License

MIT License
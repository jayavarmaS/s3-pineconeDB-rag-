# 🤖 Grounded RAG (Retrieval-Augmented Generation) Assistant

An enterprise-grade, production-ready RAG system that ingests PDF documents from AWS S3, extracts knowledge, and provides grounded responses with source citations using advanced AI models.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Usage Examples](#usage-examples)
- [How It Works](#how-it-works)
- [Features](#features)

---

## 🎯 Overview

The **Grounded RAG Assistant** is a complete end-to-end document intelligence system designed to:

- **Ingest** PDF documents from AWS S3
- **Parse & Chunk** content into manageable segments
- **Vectorize** using Amazon Bedrock's Titan Embeddings
- **Store** vectors in Pinecone for semantic search
- **Retrieve** relevant documents based on user queries
- **Ground** responses to avoid hallucinations
- **Generate** AI responses using Claude (Anthropic)
- **Citation** source documents with S3 pre-signed URLs
- **Interact** through an interactive web UI

This solution demonstrates enterprise-grade RAG architecture with proper authentication, error handling, and citation management.

---

## 🛠 Tech Stack

### Backend & Core
| Technology | Purpose | Version |
|-----------|---------|---------|
| **FastAPI** | Web Framework | 0.104.1 |
| **Python** | Programming Language | 3.11+ |
| **LangGraph** | Orchestration Framework | 0.0.50 |
| **LangChain** | LLM Integration | 0.1.5 |

### AWS Services
| Service | Purpose |
|---------|---------|
| **AWS S3** | Document Storage |
| **Amazon Bedrock** | LLM & Embeddings |
| **Bedrock Claude 3 Haiku** | Response Generation |
| **Bedrock Titan Embeddings** | Vector Generation |

### Vector & Data Storage
| Technology | Purpose | Version |
|-----------|---------|---------|
| **Pinecone** | Vector Database | 3.0.2 |
| **Boto3** | AWS SDK | 1.28.85 |

### Frontend
| Technology | Purpose |
|-----------|---------|
| **HTML5** | UI Markup |
| **CSS3** | Styling & Animations |
| **JavaScript** | Interactivity |
| **Jinja2** | Template Rendering |

### Development & Deployment
| Tool | Purpose |
|------|---------|
| **Uvicorn** | ASGI Server |
| **Python-dotenv** | Environment Management |
| **PyPDF** | PDF Parsing |
| **Pydantic** | Data Validation |

---

## 🏗 Architecture

### System Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    DOCUMENT INGESTION                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  AWS S3 Bucket                                               │
│      ↓                                                       │
│  S3 Loader (list & download files)                          │
│      ↓                                                       │
│  PDF Parser (extract text from PDFs)                        │
│      ↓                                                       │
│  Document Chunker (split into 1000-char chunks)            │
│      ↓                                                       │
│  Bedrock Titan Embeddings (generate vectors)               │
│      ↓                                                       │
│  Pinecone Vector DB (store with metadata)                  │
│                                                              │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                      QUERY PROCESSING                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  User Query (Web UI)                                        │
│      ↓                                                       │
│  FastAPI Endpoint (/chat)                                   │
│      ↓                                                       │
│  ┌──────────────────────────────────────────────┐           │
│  │         LangGraph Workflow                   │           │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  │           │
│  │  │ Retrieve │→ │ Grounding│→ │  Answer  │  │           │
│  │  └──────────┘  └──────────┘  └──────────┘  │           │
│  └──────────────────────────────────────────────┘           │
│      ↓              ↓                ↓                       │
│    Pinecone   Score Check      Claude LLM                   │
│   (top_k=5)   (≥0.50 score)   Response Gen                  │
│                                                              │
│  Response + Citations                                       │
│      ↓                                                       │
│  Citation Generator                                         │
│      ↓                                                       │
│  Generate S3 Pre-signed URLs                               │
│      ↓                                                       │
│  Return to Frontend                                         │
│                                                              │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                     USER INTERACTION                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Interactive Web UI (http://127.0.0.1:8000)                │
│      ↓                                                       │
│  Chat Interface                                             │
│      ↓                                                       │
│  Citations Modal                                            │
│      ↓                                                       │
│  View Original PDF (S3 Pre-signed URL)                     │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow

```
INGESTION PIPELINE:
S3 PDF Files → Extract Text → Split Chunks → Generate Embeddings → Store in Pinecone
                                                                          ↓
                                                                    Metadata (source, page, chunk_no, text)

RETRIEVAL PIPELINE:
User Question → Generate Query Embedding → Semantic Search in Pinecone → Top 5 Matches
                                                                               ↓
                                                                        (Ranked by similarity score)

GENERATION PIPELINE:
Top Matches + Question → Grounding Check (score ≥ 0.50?) → Claude Response → Citation Extract → Return with URLs
```

---

## 📂 Project Structure

```
pineconne_rag/
├── app.py                          # 🚀 FastAPI main application
├── run_ingestion.py                # 📥 Run document ingestion pipeline
├── requirements.txt                # 📦 Project dependencies
├── .env                            # 🔐 Environment variables (AWS credentials)
├── README.md                       # 📖 This file
│
├── config/
│   └── settings.py                 # ⚙️  Configuration & environment loading
│
├── services/                       # 🔧 AWS Service Managers
│   ├── bedrock_manager.py         # Claude LLM + Titan Embeddings
│   ├── s3_manager.py              # S3 client & operations
│   └── pinecone_manager.py        # Pinecone vector DB client
│
├── ingestion/                      # 📥 Document Ingestion Pipeline
│   ├── ingest_pipeline.py         # Main ingestion orchestrator
│   ├── s3_loader.py               # Load PDFs from S3
│   ├── pdf_parser.py              # Extract text from PDFs
│   ├── chunking.py                # Split text into chunks
│   └── pinecone_upsert.py         # Upload vectors to Pinecone
│
├── rag/                            # 🧠 RAG Logic
│   ├── retriever.py               # Semantic search & retrieval
│   ├── response_generator.py      # Claude response generation
│   ├── citation_generator.py      # Extract citations with metadata
│   └── grounding_checker.py       # Validate response grounding
│
├── graph/                          # 🔄 LangGraph Workflow
│   ├── state.py                   # Workflow state definition
│   ├── workflow.py                # Orchestration logic
│   └── nodes.py                   # (Reserved for future nodes)
│
├── templates/
│   └── index.html                 # 🌐 Web UI (Jinja2 template)
│
├── static/                         # 🎨 Frontend Assets
│   ├── script.js                  # Interactive JavaScript
│   └── style.css                  # Styling & animations
│
└── downloads/                      # 📄 Downloaded PDFs (temporary)
```

---

## 🚀 Setup & Installation

### Prerequisites

- **Python** 3.11 or higher
- **AWS Account** with Bedrock and S3 access
- **Pinecone Account** with active index
- **Git** (optional)

### Step 1: Clone Repository

```bash
git clone <repository-url>
cd pineconne_rag
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

Create `.env` file in project root:

```env
# AWS Credentials (Temporary STS Token)
AWS_ACCESS_KEY_ID=ASIA...
AWS_SECRET_ACCESS_KEY=...
AWS_SESSION_TOKEN=IQoJb3...
AWS_REGION=ap-south-1

# AWS S3
S3_BUCKET_NAME=your-bucket-name

# Pinecone
PINECONE_API_KEY=pcsk_...
PINECONE_INDEX_NAME=your-index-name
```

**Note:** Temporary credentials require `AWS_SESSION_TOKEN`. Get fresh credentials:
```bash
aws sts get-session-token --duration-seconds 3600
```

---

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `AWS_ACCESS_KEY_ID` | AWS access key | `ASIA...` |
| `AWS_SECRET_ACCESS_KEY` | AWS secret key | `s3ZY...` |
| `AWS_SESSION_TOKEN` | STS session token (for temp credentials) | `IQoJb3...` |
| `AWS_REGION` | AWS region | `ap-south-1` |
| `S3_BUCKET_NAME` | S3 bucket with PDF documents | `company-docs` |
| `PINECONE_API_KEY` | Pinecone API key | `pcsk_...` |
| `PINECONE_INDEX_NAME` | Pinecone index name | `grounded-rag` |

### Bedrock Configuration

```python
# In services/bedrock_manager.py
embeddings = BedrockEmbeddings(
    model_id="amazon.titan-embed-text-v2:0",  # Embeddings model
    region_name="ap-south-1"
)

llm = ChatBedrock(
    model_id="anthropic.claude-3-haiku-20240307-v1:0",  # Chat model
    region_name="ap-south-1"
)
```

### Pinecone Configuration

```python
# In services/pinecone_manager.py
pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(PINECONE_INDEX_NAME)
```

### Chunking Configuration

```python
# In ingestion/chunking.py
RecursiveCharacterTextSplitter(
    chunk_size=1000,        # Characters per chunk
    chunk_overlap=200       # Overlap between chunks
)
```

### Grounding Threshold

```python
# In rag/grounding_checker.py
if top_score < 0.50:  # 50% similarity threshold
    return False  # Not grounded
```

---

## 🎮 Running the Application

### 1. Start the FastAPI Server

```bash
# Development mode with auto-reload
uvicorn app:app --reload

# Production mode
uvicorn app:app --host 0.0.0.0 --port 8000
```

Server will run at: **http://127.0.0.1:8000**

### 2. Ingest Documents

First, upload PDF documents to your S3 bucket, then:

```bash
python run_ingestion.py
```

This will:
1. List all PDFs in S3
2. Download each PDF locally
3. Extract text content
4. Split into chunks
5. Generate embeddings
6. Upload vectors to Pinecone

Output:
```
STEP 1 : Started ingestion
STEP 2 : Found Files -> ['company_policy.pdf', ...]
STEP 3 : Processing -> company_policy.pdf
STEP 4 : Downloaded -> downloads/company_policy.pdf
STEP 5 : Extracted Text Length -> 45230
STEP 6 : Total Chunks -> 48
STEP 7 : Uploaded Chunks -> company_policy.pdf
STEP 8 : ALL FILES COMPLETED
```

### 3. Access Web UI

Open browser to: **http://127.0.0.1:8000**

---

## 📡 API Endpoints

### 1. Home Page
**GET** `/`

Returns interactive web UI.

```bash
curl http://127.0.0.1:8000
```

### 2. Chat Endpoint
**POST** `/chat`

Process user questions and return grounded responses with citations.

**Request:**
```json
{
  "question": "What are the company policies?"
}
```

**Response:**
```json
{
  "answer": "Based on the context provided, the key company policies include...",
  "citations": [
    {
      "id": 1,
      "source": "company_policy.pdf",
      "page": 1,
      "chunk_no": 0,
      "snippet": "Company Policy Version 9...",
      "url": "/document/company_policy.pdf"
    }
  ]
}
```

**cURL Example:**
```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the company policies?"}'
```

### 3. Open Document
**GET** `/document/{file_name}`

Get S3 pre-signed URL and redirect to PDF.

**Parameters:**
- `file_name` (string): Original S3 file name

**Response:** Redirect to S3 pre-signed URL (1-hour expiry)

**Example:**
```bash
curl -L http://127.0.0.1:8000/document/company_policy.pdf
```

---

## 💡 Usage Examples

### Example 1: Policy Question

**Question:**
```
Who is eligible for work from home?
```

**Backend Process:**
1. Generate embedding for question
2. Search Pinecone (top 5 matches)
3. Check grounding score (must be ≥ 0.50)
4. Pass to Claude with context
5. Generate grounded response
6. Extract citations from sources

**Response:**
```json
{
  "answer": "According to the company policy, employees who meet the following criteria are eligible for work from home: 1) Completion of probation period, 2) Approved by manager, 3) Role supports remote work...",
  "citations": [
    {"source": "company_policy.pdf", "page": 3, "snippet": "..."}
  ]
}
```

### Example 2: Non-Grounded Question

**Question:**
```
What is the CEO's favorite color?
```

**Backend Process:**
1. Generate embedding
2. Search Pinecone
3. Top match score: 0.25 (< 0.50 threshold)
4. Grounding check fails
5. Return fallback message

**Response:**
```json
{
  "answer": "I could not find relevant information in the uploaded documents.",
  "citations": []
}
```

### Example 3: Multi-Source Citation

**Question:**
```
What are the sustainability initiatives?
```

**Response:**
```json
{
  "answer": "The company has several sustainability initiatives: 1) Carbon emission reduction targets..., 2) Waste management programs..., 3) Energy conservation...",
  "citations": [
    {"source": "sustainability_report.pdf", "page": 2, "snippet": "..."},
    {"source": "company_policy.pdf", "page": 4, "snippet": "..."},
    {"source": "environmental_strategy.pdf", "page": 1, "snippet": "..."}
  ]
}
```

---

## 🔍 How It Works

### Document Ingestion Phase

```
1. S3 LOADER
   - List all objects in S3 bucket
   - Filter PDF files
   - Download to local /downloads folder

2. PDF PARSER
   - Use PyPDF library
   - Extract text from each page
   - Combine into single document

3. CHUNKING
   - RecursiveCharacterTextSplitter
   - Split into 1000-char chunks
   - 200-char overlap for context continuity

4. EMBEDDING GENERATION
   - Bedrock Titan Embeddings API call
   - Generate 1536-dimensional vectors
   - Attach metadata (source, page, chunk_no, text)

5. VECTOR STORAGE
   - Upsert vectors to Pinecone
   - Create unique ID (uuid4)
   - Store metadata for retrieval
```

### Query Processing Phase

```
STEP 1: EMBEDDING
├─ Convert user question to vector
├─ Use Bedrock Titan Embeddings
└─ Generate 1536-dimensional vector

STEP 2: RETRIEVAL
├─ Semantic search in Pinecone
├─ Top K=5 matches
├─ Ranked by cosine similarity
└─ Extract metadata (source, page, text)

STEP 3: GROUNDING CHECK
├─ Get top match similarity score
├─ Compare with threshold (0.50)
├─ If score < 0.50: return "Not found"
└─ If score ≥ 0.50: proceed to generation

STEP 4: RESPONSE GENERATION
├─ Combine user question + retrieved context
├─ Create system prompt: "Answer ONLY from context"
├─ Call Claude 3 Haiku via Bedrock
├─ Get response content
└─ Extract answer text

STEP 5: CITATION GENERATION
├─ Loop through matched documents
├─ Extract metadata (source, page, chunk_no)
├─ Get text snippet (first 500 chars)
├─ Generate S3 pre-signed URL
├─ Valid for 1 hour
└─ Create citation objects

STEP 6: RETURN RESPONSE
├─ Combine answer + citations
├─ Format as JSON
└─ Send to frontend
```

### LangGraph Workflow

```python
StateGraph(GraphState)
    ├─ Entry Point: "retrieve"
    │  └─ Node: retrieve_documents()
    │     └─ Call: Pinecone search
    │
    ├─ Edge: "retrieve" → "grounding"
    │  └─ Node: is_grounded()
    │     └─ Check: similarity score ≥ 0.50
    │
    └─ Edge: "grounding" → "answer"
       └─ Node: generate_answer()
          ├─ If grounded: generate response
          └─ If not: return fallback
```

### Frontend Interaction

```javascript
1. USER ENTERS QUESTION
   ├─ Input validation
   └─ Show loading state

2. FETCH REQUEST
   ├─ POST /chat with question
   ├─ Show "Thinking..." message
   └─ Wait for response

3. RENDER RESPONSE
   ├─ Display answer text
   ├─ Show citations section
   └─ Create citation buttons

4. CITATION CLICK
   ├─ Trigger showCitation()
   ├─ Display modal with details
   ├─ Show evidence snippet
   └─ Add "Open PDF" button

5. PDF ACCESS
   ├─ Click opens S3 pre-signed URL
   ├─ Browser downloads/views PDF
   └─ Valid for 1 hour
```

---

## ✨ Features

### Core Features
- ✅ **Multi-Document Ingestion**: Upload unlimited PDFs to S3
- ✅ **Semantic Search**: Find relevant content using embeddings
- ✅ **Grounding Validation**: Reduce hallucinations with similarity thresholds
- ✅ **Citation Management**: Automatic source tracking and evidence display
- ✅ **Pre-signed URLs**: Secure, time-limited PDF access
- ✅ **Interactive UI**: Real-time chat interface with modal citations

### Technical Features
- ✅ **AWS Integration**: S3, Bedrock, IAM authentication
- ✅ **Vector Database**: Pinecone for scalable similarity search
- ✅ **Orchestration**: LangGraph for workflow management
- ✅ **Error Handling**: Graceful fallbacks for poor matches
- ✅ **Environment Management**: .env based configuration
- ✅ **Async Support**: FastAPI for concurrent requests

### Security Features
- ✅ **AWS STS Tokens**: Temporary credential support
- ✅ **S3 Pre-signed URLs**: Time-limited, credential-free access
- ✅ **Environment Variables**: No hardcoded credentials
- ✅ **CORS Ready**: Can be extended for multi-domain access

---

## 📊 Performance Metrics

| Operation | Typical Time | Notes |
|-----------|-------------|-------|
| PDF Ingestion (50 pages) | 2-3 seconds | Bedrock API latency |
| Embedding Generation | 100ms-500ms | Per chunk |
| Pinecone Search | 50-150ms | Top 5 matches |
| Claude Response | 1-3 seconds | Token generation |
| Total Query Time | 2-5 seconds | End-to-end |

---

## 🐛 Troubleshooting

### Issue: "Security token invalid"
**Solution:** Refresh AWS credentials
```bash
aws sts get-session-token --duration-seconds 3600
```
Update `.env` with new token.

### Issue: "Pinecone connection failed"
**Solution:** Verify Pinecone API key and index name
```bash
# Test connection
python -c "from services.pinecone_manager import index; print(index.describe_index_stats())"
```

### Issue: "No relevant documents found"
**Solution:** Check if documents were ingested
```bash
python run_ingestion.py
```
Verify PDFs exist in S3 bucket.

### Issue: "Bedrock API not available"
**Solution:** Ensure region has Bedrock access
- Check AWS Bedrock console
- Verify IAM permissions
- Confirm region setting in `.env`

---

## 📈 Future Enhancements

- [ ] Support for document types: DOCX, TXT, PPTX
- [ ] Fine-tuned embeddings model
- [ ] Multi-turn conversation history
- [ ] Query refinement suggestions
- [ ] Document summarization
- [ ] Real-time ingestion status dashboard
- [ ] Advanced filtering (date range, document type)
- [ ] User authentication & audit logging
- [ ] Rate limiting & usage analytics
- [ ] Streaming responses for long answers

---

## 📝 License

[Add your license here]

---

## 🤝 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review AWS Bedrock documentation
3. Check Pinecone API docs
4. Verify environment configuration

---

## 📚 References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [LangChain AWS Integration](https://python.langchain.com/docs/integrations/llms/bedrock/)
- [Pinecone Vector Database](https://docs.pinecone.io/)
- [AWS Bedrock](https://aws.amazon.com/bedrock/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)

---

**Built with ❤️ using FastAPI, LangChain, AWS Bedrock, and Pinecone**

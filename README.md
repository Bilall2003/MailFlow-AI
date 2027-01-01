# AI Email Intelligence & Automation Platform

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?logo=scikitlearn&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E)
![MLflow](https://img.shields.io/badge/MLflow-0194E2)
![n8n](https://img.shields.io/badge/n8n-EA4B71?logo=n8n&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Gmail](https://img.shields.io/badge/Gmail-D14836?logo=gmail&logoColor=white)

## 📌 Project Overview

The AI Email Intelligence & Automation Platform is an end-to-end email management system that automatically processes incoming Gmail messages using a hybrid architecture combining traditional Machine Learning, Natural Language Processing (NLP), pretrained Transformers, Large Language Models (LLMs), and workflow automation.

The system automatically detects spam, assigns priority and category labels, analyzes sentiment, generates summaries, extracts actionable tasks and deadlines, and determines whether an email requires a response.

When a response is required, an AI Agent generates a context-aware reply and saves it directly to Gmail Drafts for human review and approval.

The platform also investigates the performance, computational efficiency, and cost trade-offs between a hybrid ML + LLM architecture and an LLM-only architecture.

## 🎯 Project Objectives

- Automate incoming email processing through Gmail and n8n.
- Detect suspected spam while preserving emails for manual review.
- Classify emails into multiple relevant categories.
- Identify email urgency and automatically assign priority labels.
- Analyze email sentiment using pretrained Transformers.
- Generate concise and informative email summaries.
- Extract actionable tasks, deadlines and scheduled events.
- Determine whether an incoming email requires a response.
- Generate professional, context-aware email drafts.
- Maintain processing history and prevent duplicate processing.
- Benchmark hybrid and LLM-only architectures.

## 🚀 Features

| Feature | Approach | Status |
|---|---|---|
| Spam Detection | TF-IDF + Multinomial Naive Bayes | ✅ Completed |
| Email Categorization | Multi-label OneVsRest Classification | ✅ Completed |
| Priority Detection | Logistic Regression | ✅ Completed |
| Sentiment Analysis | Pretrained Transformer | ✅ Completed |
| Email Summarization | FLAN-T5 Base | ✅ Completed |
| Reply Requirement Detection | LLM-based AI Agent | ✅ Completed |
| Intelligent Reply Generation | OpenAI Chat Model | ✅ Completed |
| Action & Deadline Extraction | LLM-based Information Extraction | ✅ Completed |
| Gmail Draft Creation | Gmail API + AI Agent | ✅ Completed |
| Automatic Spam Labeling | Gmail API | ✅ Completed |
| Automatic Priority Labeling | Dynamic Gmail Label Mapping | ✅ Completed |
| Multi-label Category Assignment | JavaScript Expressions + Gmail API | 🔄 In Progress |
| Unified ML Backend | Flask REST APIs | ✅ Completed |
| Workflow Automation | n8n | ✅ Completed |
| Experiment Tracking | MLflow | ✅ Completed |
| Gmail Integration | Gmail API + OAuth 2.0 | ✅ Completed |
| Database Schema | SQLite | ✅ Completed |
| Database API | FastAPI + Pydantic | 🔄 In Progress |
| Duplicate Processing Prevention | SQLite Primary Key Constraints | 🔄 In Progress |
| Architecture Benchmarking | Hybrid vs. LLM-only | 🔄 In Progress |
| Containerization | Docker | 📋 Planned |

## 🏗️ System Architecture

The platform follows a modular architecture where specialized machine learning models handle classification tasks, pretrained Transformers handle NLP tasks, and an AI Agent handles contextual decision-making and reply generation.

### Main Email Processing Workflow

```mermaid
flowchart TD
    A[Gmail Trigger] --> B[Prepare Email]
    B --> C[Spam Detection API]
    C --> D{Is Spam?}

    D -->|Yes| E[AI Suspected Spam Label]
    D -->|No| F[Email Processing API]

    F --> G[Priority Classification]
    F --> H[Multi-label Categorization]
    F --> I[Sentiment Analysis]
    F --> J[Email Summarization]

    G --> K[Email Analysis Results]
    H --> K
    I --> K
    J --> K

    K --> L[Assign Priority Label]
    L --> M[Assign Category Labels]
    M --> N[AI Agent]

    N --> O[Extract Actions and Deadlines]
    N --> P{Reply Required?}

    P -->|Yes| Q[Generate Context-Aware Reply]
    Q --> R[Save to Gmail Drafts]
    P -->|No| S[No Draft Required]

    R --> T[Human Review]
```

Category labeling and database integration are currently being finalized.

### Repository Architecture

[![Architecture Diagram](https://gitdiagram.com/bilall2003/ai-email-intelligence-automation-platform/diagram.png)](https://gitdiagram.com/bilall2003/ai-email-intelligence-automation-platform)

## 🧠 Machine Learning & NLP Components

### 1. Spam Detection

- TF-IDF feature extraction.
- Multinomial Naive Bayes classification.
- Hyperparameter optimization.
- Binary classification into Spam and Ham.
- Early termination of further processing for suspected spam.

Suspected spam emails receive a custom `AI Suspected Spam` Gmail label and remain accessible in the inbox for manual review.

### 2. Multi-label Email Classification

A OneVsRest classification approach allows a single email to belong to multiple categories simultaneously.

Supported categories:

- Business
- Personal
- Promotions
- Customer Support
- Job Application
- Finance & Bills
- Events & Invitations
- Travel & Bookings
- Reminders
- Newsletters

The automation maps predicted categories to their corresponding Gmail label IDs for automatic assignment.

### 3. Email Priority Classification

A custom-trained Logistic Regression model predicts email urgency across three classes.

| Priority | Description |
|---|---|
| 🔴 High | Urgent emails requiring immediate attention |
| 🟠 Medium | Important emails requiring timely attention |
| 🟢 Low | Routine and informational emails |

Predicted priorities are automatically reflected through Gmail labels.

### 4. Sentiment Analysis

A pretrained Hugging Face Transformer analyzes the emotional tone of incoming emails.

The sentiment prediction is included in the unified API response for further analysis and database storage.

### 5. Email Summarization

A pretrained FLAN-T5 Base model generates concise email summaries focusing on:

- Important decisions
- Deadlines
- Required actions
- Financial information
- Key discussion points

Summaries are generated using a length-constrained prompt.

### 6. AI Agent & Intelligent Reply Generation

An AI Agent integrated into n8n uses an OpenAI Chat Model and Gmail tools to perform contextual email analysis.

The agent is responsible for:

- Understanding incoming email context.
- Determining whether a reply is required.
- Identifying actionable tasks.
- Extracting deadlines and meeting information.
- Generating professional replies.
- Creating Gmail drafts when required.
- Avoiding unsupported commitments and invented information.

The system follows a human-in-the-loop approach.

**Generated replies are saved as drafts and are never sent automatically.**

## 📧 Example Email Processing

### Incoming Email

> Subject: Technical Interview Confirmation
>
> Dear Bilal,
>
> Congratulations! You have been shortlisted for the Junior Machine Learning Engineer position.
>
> Your interview is scheduled for January 5 at 11:00 AM. Please submit your updated CV and GitHub portfolio by January 3 and confirm your availability.
>
> Best regards,
>
> Sarah Ahmed

### Illustrative System Output

| Component | Result |
|---|---|
| Spam Detection | Ham |
| Priority | High |
| Categories | Job Application, Business, Reminders |
| Sentiment | Positive |
| Reply Required | Yes |
| Interview Date | January 5 |
| Submission Deadline | January 3 |
| Gmail Draft | Created for review |

### Extracted Actions

- Submit updated CV.
- Share GitHub portfolio.
- Confirm interview availability.

### Example Generated Draft

> Dear Sarah,
>
> Thank you for shortlisting me for the Junior Machine Learning Engineer position and sharing the interview details.
>
> My availability for January 5 at 11:00 AM is [confirm availability].
>
> GitHub Portfolio: [Insert Link]
>
> Updated CV: [Attach CV]
>
> Best regards,
>
> Bilal

## 🗄️ Database Architecture

The platform uses SQLite with a dedicated FastAPI service for persistent storage, processing history and duplicate email prevention.

The database contains four relational tables.

| Table | Responsibility |
|---|---|
| emails | Email metadata and processing status |
| predictions | ML predictions, summaries and reply decisions |
| actions | Extracted tasks and associated deadlines |
| events | Meetings, scheduled events and timestamps |

### Entity Relationship Diagram

```mermaid
erDiagram
    EMAILS ||--o| PREDICTIONS : contains
    EMAILS ||--o{ ACTIONS : contains
    EMAILS ||--o{ EVENTS : contains

    EMAILS {
        TEXT email_id PK
        TEXT sender
        TEXT subject
        TEXT received_at
        TEXT status
        DATETIME created_at
    }

    PREDICTIONS {
        INTEGER prediction_id PK
        TEXT email_id FK
        TEXT spam
        TEXT priority
        TEXT category
        TEXT sentiment
        TEXT summary
        INTEGER reply_required
        TEXT draft_id
        REAL processing_time_ms
        INTEGER tokens_used
    }

    ACTIONS {
        INTEGER action_id PK
        TEXT email_id FK
        TEXT action
        TEXT deadline
        TEXT status
    }

    EVENTS {
        INTEGER event_id PK
        TEXT email_id FK
        TEXT event_name
        TEXT event_date
        TEXT event_time
        TEXT timezone
        TEXT location
    }
```

### Database Features

- Primary and foreign key relationships.
- Duplicate email prevention through unique Gmail message IDs.
- One-to-many relationships for actions and events.
- Pydantic-based request validation.
- Parameterized SQL queries.
- Processing status tracking.
- Interactive API documentation through Swagger UI.

The database schema has been implemented, with full n8n integration currently under development.

## 🔌 REST API Architecture

The backend uses Flask for machine learning inference and FastAPI for database operations.

| Service | Framework | Port | Responsibility |
|---|---|---|---|
| Spam Detection API | Flask | 5001 | Spam classification |
| Sentiment API | Flask | 5005 | Sentiment prediction |
| Email Processing API | Flask | 5007 | Unified email analysis |
| Database API | FastAPI | 5008 | Database operations |

### Database API Endpoints

| Method | Endpoint | Purpose | Status |
|---|---|---|---|
| GET | `/` | API health check | Completed |
| POST | `/check-email` | Check existing email records | Completed |
| POST | `/save-email` | Store processing results | In Progress |
| GET | `/emails` | Retrieve stored email records | Planned |

## ⚙️ Workflow Automation with n8n

n8n manages communication between Gmail, machine learning APIs, the AI Agent and database services.

### Implemented Automation Components

- Gmail Trigger for incoming email detection.
- Email subject and body preprocessing.
- HTTP Request nodes for ML model inference.
- Conditional routing using IF nodes.
- Dynamic Gmail label assignment.
- AI Agent integration.
- Gmail draft creation.
- CSV-based batch processing.
- Sequential email processing using Loop Over Items.
- Prediction export for model evaluation.

### Authentication & Privacy

- Gmail OAuth 2.0 authentication.
- API key-based authentication for protected backend services.
- Environment variable management.
- Human approval before sending generated replies.
- Custom spam labeling without automatic email deletion.
- Separation of sensitive database files from version control.

Email content processed by the AI Agent may be transmitted to the configured LLM provider.

## 📊 Hybrid Architecture vs. LLM-Only Benchmark

An important objective of this project is to investigate whether specialized machine learning models can reduce dependency on general-purpose LLMs while maintaining competitive classification performance.

Two independent benchmark workflows have been developed.

### Architecture Comparison

| Component | Hybrid Architecture | LLM-Only Architecture |
|---|---|---|
| Spam Detection | Multinomial Naive Bayes | LLM |
| Priority Classification | Logistic Regression | LLM |
| Email Categorization | OneVsRest Classifier | LLM |
| Sentiment Analysis | Pretrained Transformer | LLM |
| Summarization | FLAN-T5 Base | LLM |
| Action Extraction | AI Agent | LLM |
| Reply Detection | AI Agent | LLM |
| Reply Generation | AI Agent | LLM |

### Benchmark Workflow

```mermaid
flowchart TD
    A[Benchmark Dataset] --> B[Email Inputs]
    A --> C[Reference Labels]

    B --> D[Hybrid Architecture]
    B --> E[LLM-Only Architecture]

    D --> F[Hybrid Results CSV]
    E --> G[LLM Results CSV]

    F --> H[Python Evaluation]
    G --> H
    C --> H

    H --> I[Classification Reports]
    H --> J[Latency Comparison]
    H --> K[Token Consumption]
    H --> L[Estimated Processing Cost]
```

### Evaluation Metrics

| Component | Evaluation Metrics |
|---|---|
| Spam Detection | Precision, Recall, F1-score |
| Priority Classification | Accuracy, Macro F1, Weighted F1 |
| Multi-label Classification | Micro F1, Macro F1 |
| Sentiment Analysis | Precision, Recall, F1-score |
| Processing Performance | Average Latency, P95 Latency |
| LLM Usage | Input and Output Token Consumption |
| Cost Efficiency | Estimated Cost per 1,000 Emails |

### Preliminary Benchmark Results

Initial priority classification evaluation was conducted using 10 synthetic emails, of which eight were legitimate emails eligible for priority evaluation.

| Metric | Hybrid Architecture | LLM-Only Architecture |
|---|---:|---:|
| Accuracy | 62.5% | 87.5% |
| Macro Precision | 0.80 | 0.89 |
| Macro Recall | 0.67 | 0.89 |
| Macro F1-score | 0.62 | 0.87 |
| Weighted F1-score | 0.63 | 0.88 |

> **Note:** These are preliminary results based on a small synthetic dataset with AI-generated reference labels that require human verification. Further evaluation is necessary before drawing conclusions about overall performance or cost efficiency.

### Research Questions

- Can specialized ML models reduce LLM token consumption?
- What classification performance trade-offs exist between both architectures?
- Which architecture provides lower processing latency?
- Can early spam detection reduce unnecessary LLM requests?
- What is the estimated processing cost of each architecture at scale?

## 🛠️ Technology Stack

### Machine Learning & Data Science

- Python
- Scikit-learn
- Pandas
- NumPy
- TF-IDF Vectorization
- Multinomial Naive Bayes
- Logistic Regression
- OneVsRest Classification
- Joblib

### Natural Language Processing

- Hugging Face Transformers
- PyTorch
- FLAN-T5 Base
- Pretrained Sentiment Analysis Models
- Text Classification
- Text Summarization

### Generative AI & Agentic Workflows

- OpenAI Chat Models
- AI Agents
- Prompt Engineering
- Tool Calling
- Structured JSON Generation
- Human-in-the-Loop Automation

### Backend Development

- Flask
- FastAPI
- Pydantic
- Uvicorn
- REST APIs
- Swagger UI
- Postman

### Automation & Integration

- n8n
- Gmail API
- OAuth 2.0
- JavaScript Expressions
- HTTP Requests
- Conditional Workflow Routing

### Database & Experiment Tracking

- SQLite
- SQL
- MLflow

### Development Tools

- Git
- GitHub
- GitHub Codespaces
- Jupyter Notebook

## 🔬 Machine Learning Development Workflow

The custom-trained machine learning components follow a structured development process.

1. Dataset collection and exploration.
2. Exploratory Data Analysis (EDA).
3. Data cleaning and preprocessing.
4. Feature extraction using TF-IDF.
5. Training and testing dataset preparation.
6. Model training and comparison.
7. Hyperparameter optimization.
8. Model evaluation using classification metrics.
9. Experiment tracking using MLflow.
10. Model serialization using Joblib.
11. REST API development using Flask.
12. Workflow integration using n8n.
13. End-to-end testing and architecture benchmarking.

## 📚 Datasets

The project uses multiple datasets for training and evaluating specialized machine learning components.

| Dataset | Purpose |
|---|---|
| Spam Classification Dataset | Spam and legitimate email detection |
| [Multi-class Email Classification](https://huggingface.co/datasets/imnim/multiclass-email-classification) | Multi-label email categorization |
| [Student Email Priority Dataset](https://huggingface.co/datasets/Davidglown123/student_email_priority_dataset_v2) | Email urgency classification |
| Custom Synthetic Email Dataset | End-to-end architecture benchmarking |

## 💻 Database API Setup

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Initialize SQLite Database

```bash
python -m database.database
```

### Start FastAPI Server

```bash
python -m database.database_api
```

### Access Interactive API Documentation

```text
http://localhost:5008/docs
```

Running the complete platform additionally requires trained model artifacts, Flask services, n8n workflows, Gmail OAuth credentials and access to a configured language model.

## 🔐 Security Considerations

- API credentials should be stored in environment variables or n8n credentials.
- Sensitive email data and SQLite database files should remain excluded from version control.
- Model-generated replies require human review before sending.
- Incoming email content should be treated as untrusted input.
- Private credentials and pinned email data should be removed from exported workflows before publication.
- Database endpoints should be authenticated before external exposure.

## 📈 Development Roadmap

- [x] Spam detection model
- [x] Multi-label email classification
- [x] Email priority classification
- [x] Sentiment analysis
- [x] Email summarization
- [x] Flask REST API development
- [x] MLflow experiment tracking
- [x] Gmail integration
- [x] n8n workflow automation
- [x] Automatic spam and priority labeling
- [x] AI Agent integration
- [x] Reply requirement detection
- [x] Automated Gmail draft generation
- [x] Action and deadline extraction
- [x] SQLite relational database schema
- [x] FastAPI initialization and request validation
- [x] Initial hybrid and LLM-only benchmark workflows
- [ ] Complete multi-label Gmail integration
- [ ] Complete database integration with n8n
- [ ] End-to-end duplicate processing prevention
- [ ] Comprehensive architecture benchmarking
- [ ] Token consumption and cost analysis
- [ ] Processing latency analysis
- [ ] Docker containerization
- [ ] Final testing and demonstration video

## 💡 Key Engineering Concepts

This project demonstrates practical implementation of:

- Hybrid AI architecture
- Traditional machine learning and Generative AI integration
- Multi-label text classification
- Transformer-based NLP pipelines
- Agentic AI and tool calling
- Human-in-the-loop automation
- REST API development
- Relational database design
- Workflow orchestration
- Experiment tracking
- Model evaluation and architecture benchmarking
- API authentication and input validation

## 📌 Project Status

**Currently under active development.**

The core machine learning models, NLP components, Gmail automation, AI Agent and automated draft generation have been implemented.

The current development phase focuses on completing database integration, duplicate processing prevention, multi-label Gmail assignment and comparative benchmarking between hybrid and LLM-only architectures.

## 👨‍💻 Author

**Bilal Ahmed**

Computer Science Student | UIT University, Karachi

Interested in Machine Learning Engineering, Data Science, Natural Language Processing, Generative AI and intelligent automation systems.

[![GitHub](https://img.shields.io/badge/GitHub-Bilall2003-181717?logo=github&logoColor=white)](https://github.com/Bilall2003)

---

⭐ If you find this project useful, consider giving it a star.

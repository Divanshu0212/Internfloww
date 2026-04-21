<div align="center">

# 🚀 InternFlow

### Comprehensive Internship Tracking & Career Platform

*Smart job matching · ML-powered recommendations · Community-driven insights · Hackathon hub*

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-4.2-092E20?style=flat-square&logo=django&logoColor=white)](https://djangoproject.com)
[![React](https://img.shields.io/badge/React-18-61DAFB?style=flat-square&logo=react&logoColor=black)](https://reactjs.org)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square&logo=docker&logoColor=white)](https://docker.com)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)](https://pytorch.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?style=flat-square&logo=postgresql&logoColor=white)](https://postgresql.org)

---

*Built for students. Powered by community. Driven by data.*

</div>

---

## 📋 Table of Contents

- [Platform Overview](#-platform-overview)
- [Smart Job Matching & ML Engine](#-smart-job-matching--ml-engine)
- [Application Tracking Dashboard](#-application-tracking-dashboard)
- [Community & Networking](#-community--networking)
- [Hackathon Hub](#-hackathon-hub)
- [Analytics & Insights](#-analytics--insights)
- [Preparation & Resources](#-preparation--resources)
- [Integrations](#-integrations)
- [Architecture](#-architecture)
- [Microservices Breakdown](#-microservices-breakdown)
- [Docker Setup](#-docker-setup)
- [ML Service Deep Dive](#-ml-service-deep-dive)
- [Roadmap](#-roadmap)
- [Getting Started](#-getting-started)

---

## 🎯 Platform Overview

InternFlow is the all-in-one career launchpad built exclusively for students and early-career professionals. By unifying the best features from LinkedIn, Glassdoor, Handshake, and Devpost — and supercharging them with machine learning — InternFlow eliminates the fragmentation of the modern job search into a single, intelligent platform.

### The Problem We Solve

| Pain Point | Before InternFlow | With InternFlow |
|---|---|---|
| **Fragmentation** | 5–10 websites + spreadsheets | One unified dashboard |
| **Blind Applications** | No insight into success rates | ML Match Score + peer data |
| **Missed Opportunities** | Manual checks daily | Smart alerts + real-time feed |
| **Skill Gaps** | Unknown until rejection | Proactive gap analysis |
| **Hackathon Discovery** | Separate platforms entirely | Native Hackathon Hub |

### Core Design Principles

- 🎯 **Unified Experience** — One platform replaces Handshake, LinkedIn, Glassdoor, Devpost, and spreadsheets
- ⚡ **Real-Time Everything** — Live job feeds, instant notifications, live application status updates
- 🔒 **Privacy First** — You control what's public; anonymous salary submissions and review modes
- 🌍 **Community Driven** — Peer insights and crowdsourced data power our analytics and recommendations

---

## 🤖 Smart Job Matching & ML Engine

InternFlow's ML recommendation engine goes far beyond keyword matching to understand your unique career profile and surface opportunities most likely to result in an offer.

### How the Algorithm Works

> **Algorithm: Collaborative Filtering + NLP Hybrid Model**
>
> InternFlow combines user-based collaborative filtering (matching you with students who have similar skill profiles) with NLP-powered semantic matching between your resume/skills and job descriptions using BERT embeddings. The model continuously retrains on outcome data — offers, rejections, response rates — to improve over time.

### Input Signals

- **Skills & Proficiency Levels** — extracted from uploaded resume or manual input (e.g., Python: Intermediate, React: Advanced)
- **Project Portfolio** — parsed from GitHub or direct upload to understand depth and domain
- **Academic Background** — major, GPA range, university tier, relevant coursework
- **Past Application Outcomes** — roles applied to, response rates, and stage reached
- **Behavioural Signals** — jobs viewed, saved, and time spent reading each listing
- **Peer Outcome Data** — anonymised success rates of students with similar profiles
- **Company Fit Score** — culture match based on stated preferences and community reviews

### The InternFlow Match Score (0–100)

Each listing displays a personalised Match Score broken down across four dimensions:

```
Match Score Breakdown
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🧠  Skills Match          ████████████████░░░░  40%
    Semantic similarity via BERT embeddings

📈  Success Probability   ████████████░░░░░░░░  30%
    Likelihood of progressing past screening

🏢  Culture Fit           ████████░░░░░░░░░░░░  20%
    Verified community culture review match

⏱️  Timeline Fit          ████░░░░░░░░░░░░░░░░  10%
    Start date, duration, and location alignment
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Skill Gap Analysis

For any job where your Match Score is below 75, InternFlow generates a **Skill Gap Report**:

- Missing skills ranked by frequency in your target role category
- Curated learning resources (courses, projects, tutorials) to close each gap
- Estimated time-to-ready projection based on learning path completion
- Automatic re-scoring as you complete courses or add new projects

### Smart Alerts & Discovery

- 📬 **Personalised daily digest** — top 5 recommended roles each morning
- ⏰ **Deadline alerts** — reminders at 7 days, 3 days, and 24 hours before close
- 💎 **Hidden gem detector** — surfaces less-competitive roles with high success probability
- 🔔 **Referral proximity alerts** — notified when a connection works at a company with an open role

---

## 📊 Application Tracking Dashboard

A fully customisable Kanban-style board purpose-built for job applications.

### Kanban Pipeline

```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│  📋 Wishlist │  │  📤 Applied  │  │ 📞 Screening │  │ 💻 Technical │  │ 🤝 Final Rnd │  │ 🎉 Offer/Rej │
│             │  │             │  │             │  │             │  │             │  │             │
│  Saved jobs │  │  Submitted  │  │  Phone/video│  │  OA or tech │  │  On-site or │  │  Outcome +  │
│  with notes │  │  + portal   │  │  + call     │  │  interview  │  │  final loop │  │  comp/notes │
│  + priority │  │  link       │  │  details    │  │  + prep     │  │             │  │             │
└─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘
```

### Power Features

- **Drag-and-drop cards** — move applications between stages with one click
- **Custom fields** — recruiter name, role ID, referral contact, comp range
- **Auto-status detection** — opt-in email parsing detects OA invites and auto-advances cards
- **Document vault** — attach resume version, cover letter, and portfolio per application
- **Interview journal** — private notes section for each interview round
- **Response rate calculator** — application-to-response conversion by category
- **Calendar view** — all deadlines and interview dates in a monthly calendar

---

## 🤝 Community & Networking

Combines the peer insight of Reddit, the professional graph of LinkedIn, and the anonymity controls of Blind — in a safe, student-focused community.

### Company Forums & Insider Intelligence

- **Per-company discussion boards** — real intern experiences and Q&A
- **Verified intern badge** — users can optionally verify past internships for credibility
- **Interview experience reports** — structured post-interview write-ups (rounds, questions, difficulty)
- **Offer comparison threads** — anonymous salary and benefits discussion by role and location
- **Recruiter AMA events** — companies host live Q&A sessions directly on InternFlow

### Network Visualisation Map

- See which alumni from your university work at your target companies
- **Connection strength scoring** — identify your warmest referral paths
- **Cold outreach templates** — personalised message drafts based on shared background
- **Connection tracking** — log outreach, responses, and referral status per contact

---

## 🏆 Hackathon Hub

InternFlow is the first internship platform to natively integrate hackathon discovery, registration, and hosting — bridging the gap between skill-building and hiring.

> **Why Hackathons?** Top tech companies use hackathon performance as a direct recruiting signal. InternFlow connects your hackathon achievements directly to your profile, making them visible to recruiters in real time.

### Discovery & Participation

- **Aggregated hackathon feed** — events from MLH, Devpost, and partner companies in one place
- **ML-powered event recommendations** — matched to your tech stack and interests
- **Team formation engine** — find collaborators by skill set, timezone, and experience level
- **Skill-tag filtering** — filter by language, domain (AI/ML, Web3, HealthTech), format, and prize pool
- **Upcoming deadlines tracker** — registration and submission countdowns
- **Past hackathon portfolio** — wins and projects linked directly to your profile

### Company-Hosted Hackathon Platform

Companies and student organisations can host their own hackathons directly on InternFlow:

| Feature | Description |
|---|---|
| 🏗️ **Event Builder** | Full wizard: branding, problem statements, rules, judging rubric, prize tiers |
| 👥 **Participant Management** | Registration forms, team limits, waitlist, automated confirmation emails |
| 📊 **Submission Portal** | GitHub link, demo video, category tagging — structured project intake |
| ⚖️ **Judging Dashboard** | Assign judges, score submissions, publish results — all in InternFlow |
| 📣 **Promotion Engine** | Auto-distribute events to relevant students by tech stack and location |
| 🔗 **Talent Pipeline** | Recruiters can fast-track top performers directly into internship pipeline |

---

## 📈 Analytics & Insights

### Personal Analytics

| Metric | Description |
|---|---|
| **Application Funnel** | Conversion rates at each stage vs. platform averages |
| **Activity Heatmap** | GitHub-style calendar with streak tracking |
| **Resume Strength Score** | NLP analysis vs. target role descriptions with feedback |
| **Time-to-Response** | Average days to hear back, benchmarked against peers |

### Market Intelligence Dashboard

- **Hiring trends by company** — which companies are actively hiring, freezing, or reducing headcount
- **Salary analytics** — percentile breakdowns by role, location, company size, and degree level (anonymously crowdsourced)
- **Application volume heatmap** — which roles are high- vs. low-competition in real time
- **Offer deadline calendar** — industry-wide offer and exploding deadline tracker
- **Return offer rates** — % of interns at each company who receive a full-time offer

### Recruiter & Company Ratings

- **Response rate scores** — companies rated on communication consistency
- **Ghosting index** — tracks companies known for disappearing post-application or post-interview
- **Diversity & inclusion metrics** — community-reported D&I culture scores per company

---

## 🎓 Preparation & Resources

### Company-Specific Prep Kits

Every company page includes a curated Prep Kit built from community-sourced interview reports:

- **Question bank** — real interview questions organised by round type (HR, technical, case, behavioural)
- **Coding challenge archive** — past OA problems with community solutions and complexity notes
- **Company culture guide** — what interviewers actually look for, based on insider reports
- **Recommended resources** — LeetCode lists, system design readings, and behavioural frameworks

### Universal Prep Tools

- **Mock interview scheduler** — connect with peers for timed sessions with structured feedback
- **Behavioural question generator** — STAR-method guided practice with AI feedback on responses
- **System design canvas** — collaborative whiteboard for architecture interview practice
- **Offer evaluation tool** — side-by-side comparison of internship offers (pay, perks, location, return offer rate)

---

## 🔌 Integrations

| Integration | Purpose |
|---|---|
| 💼 **LinkedIn** | Import work history, pull connection data for network mapping |
| 📧 **Gmail / Outlook** | Opt-in email parsing to auto-detect OA invites, rejections, and offer letters |
| 🐙 **GitHub** | Auto-populate project portfolio, display contribution graph, verify technical skills |
| 📅 **Google Calendar** | Sync interview schedules and application deadlines automatically |
| 🎓 **University SSO** | One-click sign-in with university credentials for verified student status |
| 📱 **Mobile Apps** | Native iOS and Android apps with push notifications and offline access |

---

## 🏗️ Architecture

InternFlow is built as a **microservices architecture** orchestrated with Docker Compose. Each service is independently deployable, scalable, and maintains its own database where appropriate.

```
┌─────────────────────────────────────────────────────────────────────┐
│                          CLIENT LAYER                               │
│              React 18 + TypeScript + Tailwind CSS                   │
│                    (Web)          (Mobile: React Native)            │
└──────────────────────────────┬──────────────────────────────────────┘
                               │ HTTPS / WSS
┌──────────────────────────────▼──────────────────────────────────────┐
│                          API GATEWAY                                │
│                    Nginx (reverse proxy)                            │
│              Rate limiting · Auth passthrough · Routing             │
└─────┬──────────┬──────────┬──────────┬──────────┬───────────┬───────┘
      │          │          │          │          │           │
      ▼          ▼          ▼          ▼          ▼           ▼
┌──────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
│  User &  │ │  Job   │ │  App   │ │Community│ │Hackath-│ │  ML    │
│  Auth    │ │Service │ │Tracker │ │Service │ │on Svc  │ │Service │
│ Service  │ │        │ │Service │ │        │ │        │ │        │
│ (Django) │ │(Django)│ │(Django)│ │(Django)│ │(Django)│ │(FastAPI│
│          │ │        │ │        │ │        │ │        │ │+PyTorch│
└────┬─────┘ └───┬────┘ └───┬────┘ └───┬────┘ └───┬────┘ └───┬────┘
     │           │          │          │          │           │
     ▼           ▼          ▼          ▼          ▼           ▼
┌─────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
│Postgres │ │Postgres│ │Postgres│ │Postgres│ │Postgres│ │ Redis  │
│  +Redis │ │+Elastic│ │        │ │        │ │        │ │(cache) │
└─────────┘ └────────┘ └────────┘ └────────┘ └────────┘ └────────┘
                               │
               ┌───────────────▼──────────────┐
               │        MESSAGE BROKER         │
               │    Redis Pub/Sub + Celery      │
               │   (async tasks & real-time)    │
               └───────────────────────────────┘
```

---

## 🧩 Microservices Breakdown

### 1. User & Auth Service
**Port:** `8001` | **Framework:** Django + Django REST Framework

Handles all authentication, user profiles, and skill management.

```
user-service/
├── manage.py
├── Dockerfile
├── requirements.txt
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── apps/
    ├── accounts/          # User registration, login, JWT auth
    │   ├── models.py      # User, SocialProfile
    │   ├── serializers.py
    │   ├── views.py
    │   └── urls.py
    ├── profiles/          # Skill tags, resume upload, GitHub link
    │   ├── models.py      # Profile, Skill, Experience
    │   ├── serializers.py
    │   └── views.py
    └── auth/              # OAuth2 (LinkedIn, GitHub, Google, SSO)
        ├── oauth.py
        └── jwt_utils.py
```

**Key endpoints:**
```
POST   /api/auth/register/
POST   /api/auth/login/
POST   /api/auth/refresh/
GET    /api/auth/oauth/linkedin/
GET    /api/profiles/{id}/
PUT    /api/profiles/{id}/skills/
POST   /api/profiles/{id}/resume/upload/
```

---

### 2. Job Service
**Port:** `8002` | **Framework:** Django + DRF + Elasticsearch

Aggregates job listings from external APIs, manages search and filtering.

```
job-service/
├── manage.py
├── Dockerfile
├── requirements.txt
└── apps/
    ├── listings/          # Job post models, CRUD
    │   ├── models.py      # Job, Company, Tag
    │   ├── serializers.py
    │   ├── views.py
    │   └── tasks.py       # Celery: periodic job feed sync
    ├── search/            # Elasticsearch integration
    │   ├── documents.py   # ES document mappings
    │   ├── filters.py     # Advanced filtering logic
    │   └── views.py
    └── alerts/            # User job alert preferences
        ├── models.py
        └── tasks.py       # Celery: send digest emails
```

**Key endpoints:**
```
GET    /api/jobs/                  # Paginated listing with filters
GET    /api/jobs/{id}/             # Job detail
GET    /api/jobs/search/?q=...     # Full-text Elasticsearch search
POST   /api/jobs/alerts/           # Create alert preference
GET    /api/jobs/recommended/      # ML-matched feed (calls ML service)
```

---

### 3. Application Tracker Service
**Port:** `8003` | **Framework:** Django + DRF

Manages the Kanban pipeline, documents, and deadlines for each user.

```
tracker-service/
├── manage.py
├── Dockerfile
└── apps/
    ├── applications/      # Application model with pipeline stages
    │   ├── models.py      # Application, Stage, CustomField
    │   ├── serializers.py
    │   └── views.py
    ├── documents/         # Resume/cover letter vault per application
    │   ├── models.py
    │   └── storage.py     # MinIO native client integration
    ├── journal/           # Interview notes per round
    │   ├── models.py
    │   └── views.py
    └── calendar/          # Deadline and interview calendar feed
        ├── views.py
        └── ical.py        # iCal export for Google Calendar sync
```

**Key endpoints:**
```
GET    /api/applications/                    # All applications for user
POST   /api/applications/                    # Add new application
PATCH  /api/applications/{id}/stage/         # Move Kanban stage
POST   /api/applications/{id}/documents/     # Upload doc to vault
GET    /api/applications/calendar/           # iCal feed
GET    /api/applications/stats/              # Funnel conversion stats
```

---

### 4. Community Service
**Port:** `8004` | **Framework:** Django + DRF + Django Channels (WebSocket)

Powers forums, company reviews, interview reports, and real-time discussion.

```
community-service/
├── manage.py
├── Dockerfile
└── apps/
    ├── forums/            # Company-specific discussion boards
    │   ├── models.py      # Thread, Post, Vote, Badge
    │   ├── serializers.py
    │   └── views.py
    ├── reviews/           # Interview experience structured reports
    │   ├── models.py      # InterviewReport, OfferReport
    │   └── serializers.py
    ├── network/           # Connection graph and outreach tracking
    │   ├── models.py      # Connection, OutreachLog
    │   └── graph.py       # NetworkX-based connection visualisation
    └── realtime/          # Django Channels WebSocket consumers
        └── consumers.py   # Live forum updates, AMA events
```

**Key endpoints:**
```
GET    /api/forums/{company_slug}/           # Company forum threads
POST   /api/forums/{company_slug}/threads/   # Create thread
POST   /api/reviews/interview/               # Submit interview report
GET    /api/network/visualisation/           # Connection graph data
WS     /ws/forums/{company_slug}/           # Real-time thread updates
```

---

### 5. Hackathon Service
**Port:** `8005` | **Framework:** Django + DRF

Discovery, registration, team formation, and company-hosted hackathon management.

```
hackathon-service/
├── manage.py
├── Dockerfile
└── apps/
    ├── events/            # Hackathon listings (own + aggregated)
    │   ├── models.py      # Hackathon, Track, Prize
    │   ├── serializers.py
    │   └── tasks.py       # Celery: sync from MLH/Devpost APIs
    ├── hosting/           # Company hackathon creation wizard
    │   ├── models.py      # HostedEvent, JudgingRubric, Submission
    │   ├── views.py
    │   └── judging.py     # Score aggregation and leaderboard logic
    ├── teams/             # Team formation and member matching
    │   ├── models.py      # Team, TeamInvite
    │   └── matching.py    # Skill-based teammate suggestions
    └── registrations/     # Participant management
        ├── models.py
        └── views.py
```

**Key endpoints:**
```
GET    /api/hackathons/                      # Feed with ML recommendations
POST   /api/hackathons/                      # Create hosted hackathon
POST   /api/hackathons/{id}/register/        # Register for event
GET    /api/hackathons/{id}/teams/           # Team listings
POST   /api/hackathons/{id}/submissions/     # Submit project
GET    /api/hackathons/{id}/leaderboard/     # Judging results
```

---

### 6. ML Service
**Port:** `8006` | **Framework:** FastAPI + PyTorch + HuggingFace

The standalone ML microservice. Fully decoupled so the model can be retrained and redeployed independently.

> See [ML Service Deep Dive](#-ml-service-deep-dive) for the full breakdown.

```
ml-service/
├── main.py                    # FastAPI app entry point
├── Dockerfile
├── requirements.txt
└── app/
    ├── api/
    │   ├── routes/
    │   │   ├── match.py       # Match score endpoint
    │   │   ├── recommend.py   # Job recommendation feed
    │   │   └── skill_gap.py   # Skill gap analysis
    │   └── deps.py            # Shared dependencies
    ├── models/
    │   ├── bert_encoder.py    # BERT skill/job embedding
    │   ├── collab_filter.py   # Collaborative filtering model
    │   └── hybrid.py          # Combined scoring pipeline
    ├── training/
    │   ├── dataset.py         # Data loading and preprocessing
    │   ├── train.py           # Training loop
    │   └── evaluate.py        # Evaluation metrics
    ├── schemas/
    │   ├── request.py         # Pydantic input schemas
    │   └── response.py        # Pydantic output schemas
    └── utils/
        ├── cache.py           # Redis caching for embeddings
        └── preprocess.py      # Resume and JD text cleaning
```

---

## 🐳 Docker Setup

All services are orchestrated via a single `docker-compose.yml` at the project root.

### Project Structure

```
internflow/
├── docker-compose.yml
├── docker-compose.override.yml      # Local dev overrides
├── .env.example
├── nginx/
│   └── nginx.conf                   # API gateway config
├── user-service/
├── job-service/
├── tracker-service/
├── community-service/
├── hackathon-service/
├── ml-service/
└── frontend/
```

### `docker-compose.yml`

```yaml
version: "3.9"

services:

  # ─── API Gateway ─────────────────────────────────────────
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
    depends_on:
      - user-service
      - job-service
      - tracker-service
      - community-service
      - hackathon-service
      - ml-service

  # ─── Django Microservices ─────────────────────────────────
  user-service:
    build: ./user-service
    command: gunicorn config.wsgi:application --bind 0.0.0.0:8001 --workers 3
    env_file: .env
    environment:
      - SERVICE_PORT=8001
      - DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@user-db:5432/users_db
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - user-db
      - redis
    volumes:
      - ./user-service:/app

  job-service:
    build: ./job-service
    command: gunicorn config.wsgi:application --bind 0.0.0.0:8002 --workers 3
    env_file: .env
    environment:
      - SERVICE_PORT=8002
      - DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@job-db:5432/jobs_db
      - ELASTICSEARCH_URL=http://elasticsearch:9200
      - REDIS_URL=redis://redis:6379/1
    depends_on:
      - job-db
      - elasticsearch
      - redis

  tracker-service:
    build: ./tracker-service
    command: gunicorn config.wsgi:application --bind 0.0.0.0:8003 --workers 3
    env_file: .env
    environment:
      - SERVICE_PORT=8003
      - DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@tracker-db:5432/tracker_db
      - MINIO_ENDPOINT=minio:9000
      - MINIO_ACCESS_KEY=${MINIO_ROOT_USER}
      - MINIO_SECRET_KEY=${MINIO_ROOT_PASSWORD}
      - MINIO_BUCKET_NAME=internflow-media
      - MINIO_SECURE=false
    depends_on:
      - tracker-db
      - minio

  community-service:
    build: ./community-service
    command: >
      sh -c "daphne -b 0.0.0.0 -p 8004 config.asgi:application"
    env_file: .env
    environment:
      - SERVICE_PORT=8004
      - DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@community-db:5432/community_db
      - CHANNEL_LAYERS_URL=redis://redis:6379/2
    depends_on:
      - community-db
      - redis

  hackathon-service:
    build: ./hackathon-service
    command: gunicorn config.wsgi:application --bind 0.0.0.0:8005 --workers 3
    env_file: .env
    environment:
      - SERVICE_PORT=8005
      - DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@hackathon-db:5432/hackathon_db
    depends_on:
      - hackathon-db

  ml-service:
    build: ./ml-service
    command: uvicorn main:app --host 0.0.0.0 --port 8006 --workers 2
    env_file: .env
    environment:
      - REDIS_URL=redis://redis:6379/3
      - MODEL_PATH=/app/models/weights/
    volumes:
      - ml_models:/app/models/weights
      - ./ml-service:/app
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]    # Optional: enable GPU if available

  # ─── Celery Workers ───────────────────────────────────────
  celery-job-worker:
    build: ./job-service
    command: celery -A config worker -Q jobs -l info
    env_file: .env
    environment:
      - DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@job-db:5432/jobs_db
      - CELERY_BROKER_URL=redis://redis:6379/4
    depends_on:
      - job-db
      - redis

  celery-beat:
    build: ./job-service
    command: celery -A config beat -l info --scheduler django_celery_beat.schedulers:DatabaseScheduler
    env_file: .env
    depends_on:
      - redis

  # ─── Databases (one per service) ─────────────────────────
  user-db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: users_db
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - user_db_data:/var/lib/postgresql/data

  job-db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: jobs_db
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - job_db_data:/var/lib/postgresql/data

  tracker-db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: tracker_db
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - tracker_db_data:/var/lib/postgresql/data

  community-db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: community_db
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - community_db_data:/var/lib/postgresql/data

  hackathon-db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: hackathon_db
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - hackathon_db_data:/var/lib/postgresql/data

  # ─── Shared Infrastructure ────────────────────────────────
  redis:
    image: redis:7-alpine
    command: redis-server --maxmemory 512mb --maxmemory-policy allkeys-lru
    volumes:
      - redis_data:/data

  elasticsearch:
    image: elasticsearch:8.11.0
    environment:
      - discovery.type=single-node
      - xpack.security.enabled=false
      - ES_JAVA_OPTS=-Xms512m -Xmx512m
    volumes:
      - es_data:/usr/share/elasticsearch/data

  # ─── File Storage (MinIO — free, self-hosted object storage) ──
  minio:
    image: minio/minio
    command: server /data --console-address ":9001"
    environment:
      MINIO_ROOT_USER: ${MINIO_ROOT_USER}
      MINIO_ROOT_PASSWORD: ${MINIO_ROOT_PASSWORD}
    ports:
      - "9000:9000"   # MinIO S3-compatible API
      - "9001:9001"   # Web console → http://localhost:9001
    volumes:
      - minio_data:/data

volumes:
  user_db_data:
  job_db_data:
  tracker_db_data:
  community_db_data:
  hackathon_db_data:
  redis_data:
  es_data:
  ml_models:
  minio_data:
```

### MinIO Storage Integration (Native Client)

InternFlow uses the **MinIO Python SDK** directly — no AWS boto3 shim required. This gives first-class access to MinIO's API with a lighter dependency footprint.

#### `tracker-service/config/settings.py`

```python
# tracker-service/config/settings.py
from minio import Minio

MINIO_ENDPOINT    = env("MINIO_ENDPOINT", default="minio:9000")   # host:port, no http://
MINIO_ACCESS_KEY  = env("MINIO_ACCESS_KEY")
MINIO_SECRET_KEY  = env("MINIO_SECRET_KEY")
MINIO_BUCKET_NAME = env("MINIO_BUCKET_NAME", default="internflow-media")
MINIO_SECURE      = env.bool("MINIO_SECURE", default=False)        # Set True + TLS in production

# Initialise the MinIO client (import this instance in views/storage modules)
MINIO_CLIENT = Minio(
    MINIO_ENDPOINT,
    access_key=MINIO_ACCESS_KEY,
    secret_key=MINIO_SECRET_KEY,
    secure=MINIO_SECURE,
)

# Ensure bucket exists on startup
if not MINIO_CLIENT.bucket_exists(MINIO_BUCKET_NAME):
    MINIO_CLIENT.make_bucket(MINIO_BUCKET_NAME)
```

#### `tracker-service/apps/documents/storage.py`

```python
# tracker-service/apps/documents/storage.py
import io
import uuid
from datetime import timedelta
from django.conf import settings

minio_client = settings.MINIO_CLIENT
bucket       = settings.MINIO_BUCKET_NAME


def upload_document(file_obj, filename: str, content_type: str = "application/octet-stream") -> str:
    """Upload a file to MinIO and return its object name (key)."""
    object_name = f"documents/{uuid.uuid4()}/{filename}"
    data = file_obj.read()
    minio_client.put_object(
        bucket,
        object_name,
        io.BytesIO(data),
        length=len(data),
        content_type=content_type,
    )
    return object_name


def get_presigned_url(object_name: str, expires_seconds: int = 3600) -> str:
    """Generate a time-limited presigned download URL for a document."""
    return minio_client.presigned_get_object(
        bucket,
        object_name,
        expires=timedelta(seconds=expires_seconds),
    )


def delete_document(object_name: str) -> None:
    """Delete a document from MinIO."""
    minio_client.remove_object(bucket, object_name)
```

#### `tracker-service/requirements.txt` (relevant excerpt)

```
# MinIO native Python SDK — replaces django-storages + boto3
minio==7.2.7
```

> **MinIO Web Console** — browse uploaded files, create buckets, and manage access at `http://localhost:9001` after running `docker compose up`.

---

### Individual Service Dockerfile (Django)

Each Django service uses this common pattern:

```dockerfile
# user-service/Dockerfile
FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput

EXPOSE 8001

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8001", "--workers", "3"]
```

### ML Service Dockerfile (FastAPI + PyTorch)

```dockerfile
# ml-service/Dockerfile
FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    gcc g++ \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Install PyTorch (CPU build; swap for CUDA URL if GPU available)
RUN pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Download base BERT model at build time so container is self-contained
RUN python -c "from transformers import AutoTokenizer, AutoModel; \
    AutoTokenizer.from_pretrained('sentence-transformers/all-MiniLM-L6-v2'); \
    AutoModel.from_pretrained('sentence-transformers/all-MiniLM-L6-v2')"

EXPOSE 8006

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8006", "--workers", "2"]
```

### Nginx Config

```nginx
# nginx/nginx.conf
upstream user_service    { server user-service:8001; }
upstream job_service     { server job-service:8002; }
upstream tracker_service { server tracker-service:8003; }
upstream community_svc   { server community-service:8004; }
upstream hackathon_svc   { server hackathon-service:8005; }
upstream ml_service      { server ml-service:8006; }

server {
    listen 80;

    location /api/auth/         { proxy_pass http://user_service; }
    location /api/profiles/     { proxy_pass http://user_service; }
    location /api/jobs/         { proxy_pass http://job_service; }
    location /api/applications/ { proxy_pass http://tracker_service; }
    location /api/forums/       { proxy_pass http://community_svc; }
    location /api/reviews/      { proxy_pass http://community_svc; }
    location /api/network/      { proxy_pass http://community_svc; }
    location /api/hackathons/   { proxy_pass http://hackathon_svc; }
    location /api/ml/           { proxy_pass http://ml_service; }

    # WebSocket support for real-time community features
    location /ws/ {
        proxy_pass http://community_svc;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

### Quick Start Commands

```bash
# Clone and configure
git clone https://github.com/your-org/internflow.git
cd internflow
cp .env.example .env
# Edit .env with your secrets

# Build and start all services
docker compose up --build

# Run migrations for all Django services
docker compose exec user-service python manage.py migrate
docker compose exec job-service python manage.py migrate
docker compose exec tracker-service python manage.py migrate
docker compose exec community-service python manage.py migrate
docker compose exec hackathon-service python manage.py migrate

# Create Elasticsearch index for job search
docker compose exec job-service python manage.py search_index --rebuild

# Seed initial ML model weights
docker compose exec ml-service python training/train.py --epochs 5

# Access the platform
# API Gateway: http://localhost:80
# ML Service docs: http://localhost:8006/docs
# MinIO Console: http://localhost:9001
```

---

## 🧠 ML Service Deep Dive

### Architecture

The ML service is a **FastAPI** application that exposes three core endpoints, backed by a hybrid PyTorch model stored on a shared Docker volume.

### Model: Hybrid Scoring Pipeline

```python
# ml-service/app/models/hybrid.py

import torch
import torch.nn as nn
from .bert_encoder import BERTSkillEncoder
from .collab_filter import CollaborativeFilter

class InternFlowMatchModel(nn.Module):
    """
    Hybrid model combining:
      1. BERT semantic skill-to-job matching
      2. Collaborative filtering from peer outcome data
      3. Learned weighting layer
    """
    def __init__(self, num_users: int, num_jobs: int, embed_dim: int = 64):
        super().__init__()
        self.bert_encoder = BERTSkillEncoder()          # Sentence-BERT
        self.collab_filter = CollaborativeFilter(
            num_users=num_users,
            num_jobs=num_jobs,
            embed_dim=embed_dim
        )
        # Weighting layer: combines bert score + cf score + feature vector
        self.score_head = nn.Sequential(
            nn.Linear(3, 32),
            nn.ReLU(),
            nn.Linear(32, 1),
            nn.Sigmoid()
        )

    def forward(
        self,
        user_id: torch.Tensor,
        job_id: torch.Tensor,
        user_skill_text: list[str],
        job_description_text: list[str],
        feature_vector: torch.Tensor      # [culture_fit, timeline_fit]
    ) -> torch.Tensor:
        # Semantic similarity score (BERT)
        user_emb = self.bert_encoder(user_skill_text)
        job_emb  = self.bert_encoder(job_description_text)
        semantic_score = torch.cosine_similarity(user_emb, job_emb, dim=-1)

        # Collaborative filtering score
        cf_score = self.collab_filter(user_id, job_id)

        # Combine all signals
        combined = torch.stack([semantic_score, cf_score, feature_vector[:, 0]], dim=-1)
        return self.score_head(combined).squeeze(-1)
```

### BERT Skill Encoder

```python
# ml-service/app/models/bert_encoder.py

from transformers import AutoTokenizer, AutoModel
import torch
import torch.nn.functional as F

class BERTSkillEncoder(torch.nn.Module):
    MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

    def __init__(self):
        super().__init__()
        self.tokenizer = AutoTokenizer.from_pretrained(self.MODEL_NAME)
        self.model = AutoModel.from_pretrained(self.MODEL_NAME)

    def mean_pool(self, token_embeddings, attention_mask):
        mask = attention_mask.unsqueeze(-1).expand(token_embeddings.size()).float()
        return torch.sum(token_embeddings * mask, 1) / torch.clamp(mask.sum(1), min=1e-9)

    def forward(self, texts: list[str]) -> torch.Tensor:
        encoded = self.tokenizer(
            texts, padding=True, truncation=True,
            max_length=256, return_tensors="pt"
        )
        with torch.no_grad():
            output = self.model(**encoded)
        embeddings = self.mean_pool(output.last_hidden_state, encoded["attention_mask"])
        return F.normalize(embeddings, p=2, dim=1)
```

### FastAPI Endpoints

```python
# ml-service/app/api/routes/match.py

from fastapi import APIRouter, Depends
from app.schemas.request import MatchRequest
from app.schemas.response import MatchResponse
from app.models.hybrid import InternFlowMatchModel
from app.utils.cache import get_cached_score, cache_score

router = APIRouter(prefix="/match", tags=["Match Score"])

@router.post("/score", response_model=MatchResponse)
async def get_match_score(req: MatchRequest, model: InternFlowMatchModel = Depends(get_model)):
    """
    Returns a 0–100 match score for a user-job pair,
    broken down into: skills, success_probability, culture_fit, timeline_fit.
    """
    cache_key = f"match:{req.user_id}:{req.job_id}"
    cached = await get_cached_score(cache_key)
    if cached:
        return cached

    scores = model(
        user_id=req.user_id_tensor,
        job_id=req.job_id_tensor,
        user_skill_text=[req.user_skills_text],
        job_description_text=[req.job_description],
        feature_vector=req.feature_tensor
    )

    result = MatchResponse(
        user_id=req.user_id,
        job_id=req.job_id,
        total_score=round(float(scores[0]) * 100, 1),
        breakdown={
            "skills_match": ...,
            "success_probability": ...,
            "culture_fit": ...,
            "timeline_fit": ...,
        }
    )
    await cache_score(cache_key, result, ttl=3600)
    return result
```

```python
# ml-service/app/api/routes/skill_gap.py

@router.post("/skill-gap", response_model=SkillGapResponse)
async def get_skill_gap(req: SkillGapRequest):
    """
    For a user-job pair with match score < 75,
    returns missing skills ranked by importance + curated resources.
    """
    user_skills = set(req.user_skills)
    required_skills = extract_skills_from_jd(req.job_description)   # NLP extraction
    missing = [s for s in required_skills if s not in user_skills]

    ranked_gaps = rank_by_frequency(missing, category=req.job_category)

    return SkillGapResponse(
        missing_skills=ranked_gaps,
        resources=fetch_resources_for_skills(ranked_gaps),
        estimated_weeks_to_ready=estimate_learning_time(ranked_gaps)
    )
```

### Training Pipeline

```python
# ml-service/training/train.py

"""
Run with: python training/train.py --epochs 20 --batch-size 256
Or inside Docker: docker compose exec ml-service python training/train.py
"""

import argparse
import torch
from torch.optim import AdamW
from dataset import InternFlowDataset
from app.models.hybrid import InternFlowMatchModel

def train(epochs: int, batch_size: int):
    dataset = InternFlowDataset(
        applications_path="data/applications.parquet",   # Outcome data
        jobs_path="data/jobs.parquet",
        users_path="data/users.parquet"
    )
    loader = torch.utils.data.DataLoader(dataset, batch_size=batch_size, shuffle=True)
    model = InternFlowMatchModel(num_users=dataset.num_users, num_jobs=dataset.num_jobs)
    optimizer = AdamW(model.parameters(), lr=2e-4)
    criterion = torch.nn.BCELoss()

    for epoch in range(epochs):
        model.train()
        total_loss = 0.0
        for batch in loader:
            optimizer.zero_grad()
            scores = model(**batch["inputs"])
            loss = criterion(scores, batch["labels"].float())
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
        print(f"Epoch {epoch+1}/{epochs}  Loss: {total_loss/len(loader):.4f}")

    torch.save(model.state_dict(), "models/weights/internflow_v1.pt")
    print("Model saved.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--epochs", type=int, default=10)
    parser.add_argument("--batch-size", type=int, default=256)
    args = parser.parse_args()
    train(args.epochs, args.batch_size)
```

### ML Service `requirements.txt`

```
fastapi==0.110.0
uvicorn[standard]==0.29.0
torch==2.2.0
transformers==4.39.0
sentence-transformers==2.6.1
pydantic==2.6.0
redis==5.0.3
numpy==1.26.4
pandas==2.2.1
scikit-learn==1.4.1
```

---

## 📅 Roadmap

| Phase | Timeline | Milestones |
|---|---|---|
| **Phase 1** | Months 1–3 | Core tracking dashboard, job aggregation, user profiles, ML matching v1 (rule-based) |
| **Phase 2** | Months 4–6 | BERT match score v2, company forums, network visualisation, GitHub + Calendar integrations |
| **Phase 3** | Months 7–9 | Hackathon Hub launch, company hackathon hosting, salary analytics, mobile apps |
| **Phase 4** | Months 10–12 | Recruiter portal, AI mock interview feedback, university SSO, international expansion |

---

## 🚀 Getting Started

### For Students

1. Sign up with your university email or LinkedIn account
2. Build your profile — upload your resume, connect GitHub, and tag your skills
3. Explore your personalised job feed — review Match Scores and apply directly
4. Track every application on your Kanban board and set deadline alerts
5. Join company forums, browse prep kits, and find your next hackathon

### For Companies

1. Create a recruiter account and set up your company page
2. Post internship listings with structured role requirements for optimal ML matching
3. Host a hackathon to identify and pipeline top talent
4. Access the recruiter dashboard to view candidate match scores and application flows

### Environment Variables

```bash
# .env.example

# Shared
SECRET_KEY=your-django-secret-key
POSTGRES_PASSWORD=your-db-password
REDIS_URL=redis://redis:6379/0

# OAuth
LINKEDIN_CLIENT_ID=
LINKEDIN_CLIENT_SECRET=
GITHUB_CLIENT_ID=
GITHUB_CLIENT_SECRET=
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=

# External APIs
DEVPOST_API_KEY=
MLH_API_KEY=

# MinIO (self-hosted object storage — native SDK, no AWS shim)
MINIO_ROOT_USER=internflow
MINIO_ROOT_PASSWORD=your-minio-password
MINIO_ENDPOINT=minio:9000          # host:port only — no http:// prefix
MINIO_ACCESS_KEY=internflow
MINIO_SECRET_KEY=your-minio-password
MINIO_BUCKET_NAME=internflow-media
MINIO_SECURE=false                 # Set to true and configure TLS in production

# Email (notifications)
EMAIL_HOST=smtp.sendgrid.net
EMAIL_HOST_USER=apikey
SENDGRID_API_KEY=
```

---

<div align="center">

**Built for students. Powered by community. Driven by data.**

© 2025 InternFlow. All rights reserved.

</div>
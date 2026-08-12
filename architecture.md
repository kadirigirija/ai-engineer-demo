# AI Intelligence Graph - Technical Architecture

## 1. Overview

The system is designed as a scalable data ingestion
pipeline for startups, products, research papers,
jobs and AI news.

## 2. Data Flow

Sources
↓
Crawler Workers
↓
Raw Data
↓
Cleaning and Normalization
↓
Freshness Validation
↓
LLM Extraction
↓
Entity Resolution
↓
Deduplication
↓
Structured Storage
↓
Google Sheets

## 3. Scale Strategy

Crawler workers are stateless and can run in parallel.

For 500,000+ records, additional workers can be added
without changing the core crawler logic.

A queue-based architecture can distribute URLs across
multiple workers.

## 4. LLM Strategy

The extraction layer uses a fallback approach:

Gemini
↓
Groq
↓
DeepSeek

If an LLM provider returns a rate-limit error,
exponential backoff with jitter is applied.

Large content is split into smaller semantic chunks
to prevent 413 payload errors.

## 5. Freshness

Each news and job record receives a normalized
publication timestamp.

Records older than 24 hours are rejected.

A unique source URL and content hash can be used to
prevent duplicate processing across crawler workers.

## 6. Entity Resolution

Organization names are normalized and compared
against a canonical entity list.

Example:

Open AI
OpenAI Inc.
OpenAI, Inc.

are mapped to:

OpenAI

## 7. Storage

A relational database such as PostgreSQL can be used
for structured entities and source records.

A graph database can later represent relationships
between startups, products, founders, papers and
repositories.

## 8. Anti-Bot Strategy

For JavaScript-rendered sources, Playwright can be
used.

For strongly protected domains, the system should
prefer permitted APIs, feeds or licensed sources
rather than attempting to bypass security controls.

## 9. Reliability

The system uses:

- retries
- exponential backoff
- jitter
- timeouts
- structured logging
- source URL tracking
- deduplication
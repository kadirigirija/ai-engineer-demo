# AI Intelligence Graph - Demo

## Overview

This project implements a data ingestion pipeline for
AI startups, products, research papers, jobs and news.

## Architecture

Data Sources
    ↓
Async / Automated Crawlers
    ↓
Data Cleaning
    ↓
Freshness Filtering
    ↓
LLM Extraction
    ↓
Entity Resolution
    ↓
Structured Data
    ↓
Google Sheets

## Technologies

- Python
- Requests
- Pandas
- Feedparser
- BeautifulSoup
- RapidFuzz
- LLM APIs

## Research Papers

The pipeline collects AI research papers from arXiv
and stores title, authors, paper URL and publication date.

## Entity Resolution

The system normalizes variations of organization names
and maps them to canonical names.

Example:

Open AI → OpenAI
OpenAI Inc. → OpenAI
OPENAI → OpenAI

## LLM Fallback

The planned LLM fallback chain is:

Gemini → Groq → DeepSeek

If one provider fails, the next provider can be used.

## Error Handling

429 errors are handled using exponential backoff
with jitter.

413 errors are handled by chunking large content
before sending it to an LLM.

## Freshness

News and jobs are filtered to retain content
published within the previous 24 hours.

## Scaling

The architecture is designed around independent
crawler workers so that additional infrastructure
can be added when processing hundreds of thousands
of records.

## Data Quality

Each record retains its original source URL.
No synthetic records are inserted.
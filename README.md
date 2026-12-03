
# LeadPilot AI 🚀

An AI-powered sales prospecting and outreach platform built
using Python, Streamlit, Claude API and SQLite.

## Features

- AI-powered prospect intelligence
- Explainable lead scoring (0-100)
- Ideal Customer Profile matching
- Personalized cold email generation
- LinkedIn connection message generation
- Automated follow-up message drafting
- SQLite-based lead management
- Outreach status tracking
- CSV campaign export
- Sales intelligence dashboard

## Tech Stack

- Python
- Streamlit
- Anthropic Claude API
- SQLite
- Pandas

## Installation

1. Clone the repository.

2. Install dependencies:

   pip install -r requirements.txt

3. Configure your .env file:

   ANTHROPIC_API_KEY=your_api_key
   ANTHROPIC_MODEL=your_supported_model

4. Run the application:

   streamlit run app.py

## Architecture

Streamlit Frontend
       |
Python Backend
       |
Claude API + Scoring Engine
       |
SQLite Database
       |
Dashboard and CSV Export

## Future Improvements

- Public web-source research integration
- CRM integrations
- Email sending with user approval
- Semantic ICP matching
- Outreach performance analytics

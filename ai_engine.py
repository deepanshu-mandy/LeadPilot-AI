
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


# ==========================================
# AI PERFORMANCE METRICS
# ==========================================

_generation_metrics = {
    "attempts": 0,
    "successes": 0,
    "failures": 0,
    "total_time": 0.0
}


def get_generation_metrics():
    """Return AI generation performance metrics."""

    attempts = _generation_metrics["attempts"]
    successes = _generation_metrics["successes"]
    failures = _generation_metrics["failures"]
    total_time = _generation_metrics["total_time"]

    return {
        "attempts": attempts,
        "successes": successes,
        "failures": failures,
        "success_rate": round(
            (successes / attempts) * 100, 2
        ) if attempts else 0,
        "average_time": round(
            total_time / attempts, 2
        ) if attempts else 0,
        "total_time": round(total_time, 2)
    }


def generate_outreach(
    name,
    company,
    role,
    industry,
    company_size,
    context,
    product,
    objective,
    tone,
    length,
    score,
    priority,
    sender_name=""
):
    """
    Generate personalized B2B sales outreach using Gemini.
    Track generation performance.
    """

    start_time = time.perf_counter()
    _generation_metrics["attempts"] += 1

    try:

        if not API_KEY:
            raise ValueError(
                "GEMINI_API_KEY missing. Check your .env file."
            )

        client = genai.Client(api_key=API_KEY)

        prospect_name = name.strip() if name else ""
        company_name = company.strip() if company else ""
        sender_name = sender_name.strip() if sender_name else ""

        prompt = f"""
You are an expert B2B Sales Development Representative.

Your task is to create personalized sales outreach.

PROSPECT INFORMATION:
Name: {prospect_name or "Not provided"}
Company: {company_name or "Not provided"}
Job Role: {role or "Not provided"}
Industry: {industry or "Not provided"}
Company Size: {company_size or "Not provided"}
Business Context: {context or "Not provided"}

OUR OFFERING:
Product/Service: {product or "Not provided"}
Outreach Objective: {objective or "Start a conversation"}
Tone: {tone or "Professional"}
Preferred Length: {length or "Short"}

LEAD INFORMATION:
Lead Score: {score}
Priority: {priority}

SENDER INFORMATION:
Sender Name: {sender_name or "Not provided"}

STRICT PERSONALIZATION RULES:
1. Use the actual prospect name when available.
2. Mention the actual company name when available.
3. Personalize the message using the role, industry and business context.
4. Never use placeholders such as [Name], [Company Name], [Your Company], [Your Name], or [X].
5. Never invent customer names, client examples, partnerships or testimonials.
6. Never invent statistics, percentages, savings or guaranteed results.
7. Never invent the sender's name. If it is not provided, omit the sender name.
8. Do not invent specific meeting dates or times.
9. Do not assume facts about the prospect's company that were not provided.
10. If information is missing, omit it naturally.
11. Keep the message relevant, conversational and professional.
12. Avoid generic openings such as "I hope this email finds you well."

GENERATE THESE SIX SECTIONS:

1. PROSPECT INTELLIGENCE
Briefly explain the prospect's likely business priorities.
Clearly distinguish assumptions from supplied facts.

2. POTENTIAL PAIN POINTS
List three relevant potential business challenges.

3. BUSINESS OPPORTUNITIES
Explain how our product could help.

4. COLD EMAIL
Include a subject line and personalized email.

5. LINKEDIN MESSAGE
Write a short personalized connection or outreach message.

6. FOLLOW-UP SEQUENCE
Generate two concise follow-up messages.

Return clean, readable text with section headings.
Do not include explanations about your instructions.
"""

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        if not response.text:
            raise ValueError(
                "Gemini returned an empty response."
            )

        result = response.text.strip()

        _generation_metrics["successes"] += 1

        return result

    except Exception as e:

        _generation_metrics["failures"] += 1

        raise RuntimeError(
            f"Gemini outreach generation failed: {str(e)}"
        ) from e

    finally:

        elapsed = time.perf_counter() - start_time

        _generation_metrics["total_time"] += elapsed

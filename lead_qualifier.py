"""
AI Lead Qualifier
-----------------
Uses OpenAI GPT to analyze and score inbound leads based on their profile.
Outputs a qualification score, reasoning, and recommended next action.
"""

import os
import json
import csv


def validate_result(data):
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    score = data.get("score")
    if type(score) is not int or not 1 <= score <= 100:
        raise ValueError("Invalid lead score")
    for key in ("reasoning", "next_action"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError("Missing " + key)
    signals = data.get("key_signals")
    if not isinstance(signals, list) or not all(isinstance(x, str) and x.strip() for x in signals):
        raise ValueError("Invalid signals")
    tier = "Hot" if score >= 70 else "Warm" if score >= 40 else "Cold"
    return dict(score=score, tier=tier, reasoning=data["reasoning"],
                next_action=data["next_action"], key_signals=signals)


SYSTEM_PROMPT = """
You are an expert B2B sales qualification AI. Your job is to analyze a lead's profile
and return a structured JSON qualification report.

Given a lead's information, you must respond ONLY with a valid JSON object in this exact format:
{
  "score": <integer 1-100>,
  "tier": "<Hot | Warm | Cold>",
  "reasoning": "<2-3 sentence explanation>",
  "next_action": "<specific recommended sales action>",
  "key_signals": ["<signal1>", "<signal2>", "<signal3>"]
}

Scoring guidelines:
- 70-100 = Hot (strong fit, high intent, decision-maker)
- 40-69  = Warm (potential fit, needs nurturing)
- 1-39   = Cold (poor fit or low intent)
"""


def qualify_lead(lead: dict) -> dict:
    """Send a lead to OpenAI and return the qualification result."""

    lead_summary = "\n".join([f"{k}: {v}" for k, v in lead.items()])

    from openai import OpenAI
    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Qualify this lead:\n\n{lead_summary}"}
        ],
        temperature=0.3
    )

    raw = response.choices[0].message.content.strip()

    # Strip markdown code fences if existent
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    result = json.loads(raw)
    return validate_result(result)


def process_leads(leads: list[dict]) -> list[dict]:
    """Process a list of leads and return enriched results."""
    results = []
    for i, lead in enumerate(leads, 1):
        print(f"  Qualifying lead {i}/{len(leads)}: {lead.get('name', 'Unknown')}...")
        qualification = qualify_lead(lead)
        enriched = {**lead, **qualification}
        results.append(enriched)
    return results


def save_results(results: list[dict], output_path: str = "outputs/qualified_leads.json"):
    """Save results to a JSON file."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n✅ Results saved to {output_path}")


def print_summary(results: list[dict]):
    """Print a clean summary table to the console."""
    print("\n" + "=" * 65)
    print(f"{'NAME':<22} {'COMPANY':<20} {'SCORE':>5}  {'TIER'}")
    print("=" * 65)
    for r in sorted(results, key=lambda x: x["score"], reverse=True):
        tier_icon = {"Hot": "🔥", "Warm": "🌤️", "Cold": "🧊"}.get(r["tier"], "")
        print(f"{r.get('name',''):<22} {r.get('company',''):<20} {r['score']:>5}  {tier_icon} {r['tier']}")
    print("=" * 65)

    hot = sum(1 for r in results if r["tier"] == "Hot")
    warm = sum(1 for r in results if r["tier"] == "Warm")
    cold = sum(1 for r in results if r["tier"] == "Cold")
    print(f"\nTotal: {len(results)} leads  |  🔥 Hot: {hot}  |  🌤️  Warm: {warm}  |  🧊 Cold: {cold}\n")


# ── Demo leads ──────────────────────────────────────────────────────────────

SAMPLE_LEADS = [
    {
        "name": "Maria Papadopoulos",
        "company": "Hellas Logistics S.A.",
        "role": "Chief Operations Officer",
        "company_size": "200 employees",
        "industry": "Logistics & Supply Chain",
        "inquiry": "Looking to automate our lead follow-up and CRM data entry. Budget approved.",
        "source": "LinkedIn outreach"
    },
    {
        "name": "Nikos Stavros",
        "company": "TechStart GR",
        "role": "Junior Developer",
        "company_size": "5 employees",
        "industry": "Software",
        "inquiry": "Just curious about AI tools, no specific project yet.",
        "source": "Website contact form"
    },
    {
        "name": "Elena Constantinou",
        "company": "MedTech Innovations",
        "role": "Head of Digital Transformation",
        "company_size": "500 employees",
        "industry": "Healthcare Technology",
        "inquiry": "Need AI solution for patient intake automation. Evaluating 3 vendors.",
        "source": "Referral"
    },
    {
        "name": "Dimitris Alexiou",
        "company": "Aegean Hotels Group",
        "role": "Marketing Director",
        "company_size": "1200 employees",
        "industry": "Hospitality",
        "inquiry": "Want to explore AI-generated content for seasonal campaigns. Timeline: Q2.",
        "source": "Conference"
    }
]


if __name__ == "__main__":
    print("\n🤖 AI Lead Qualifier — Starting...\n")

    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY environment variable not set.")
        print("   Run: export OPENAI_API_KEY='your-key-here'\n")
        exit(1)

    results = process_leads(SAMPLE_LEADS)
    print_summary(results)
    save_results(results)



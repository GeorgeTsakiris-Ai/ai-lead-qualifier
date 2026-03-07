# 🤖 AI Lead Qualifier

A Python-powered AI system that automatically qualifies inbound B2B leads using OpenAI GPT. Each lead receives a **score (1–100)**, a **tier (Hot / Warm / Cold)**, a **reasoning summary**, a **recommended next action**, and **key signals** — all generated instantly.

---

## 🎯 What It Does

| Input | Output |
|---|---|
| Lead name, company, role, inquiry | Score 1–100 |
| Company size & industry | Tier: 🔥 Hot / 🌤️ Warm / 🧊 Cold |
| Lead source | Reasoning + next action |

---

## 🚀 Quickstart

### 1. Clone the repo
```bash
git clone https://github.com/GeorgeTsakiris-Ai/ai-lead-qualifier.git
cd ai-lead-qualifier
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your OpenAI API key
```bash
export OPENAI_API_KEY="your-key-here"
```

### 4. Run it
```bash
python lead_qualifier.py
```

---

## 📊 Example Output

```
=================================================================
NAME                   COMPANY               SCORE  TIER
=================================================================
Elena Constantinou     MedTech Innovations      91  🔥 Hot
Maria Papadopoulos     Hellas Logistics S.A.    84  🔥 Hot
Dimitris Alexiou       Aegean Hotels Group      62  🌤️  Warm
Nikos Stavros          TechStart GR             21  🧊 Cold
=================================================================

Total: 4 leads  |  🔥 Hot: 2  |  🌤️  Warm: 1  |  🧊 Cold: 1
```

Full results with reasoning are saved to `outputs/qualified_leads.json`.

---

## 🔧 Customize Your Leads

Edit the `SAMPLE_LEADS` list in `lead_qualifier.py` with your own lead data:

```python
SAMPLE_LEADS = [
    {
        "name": "Your Lead Name",
        "company": "Company Ltd",
        "role": "CEO",
        "company_size": "50 employees",
        "industry": "Finance",
        "inquiry": "Interested in automating our reporting pipeline.",
        "source": "LinkedIn"
    },
    # add more leads...
]
```

---

## 🗂️ Project Structure

```
ai-lead-qualifier/
├── lead_qualifier.py       # Main script
├── requirements.txt        # Dependencies
├── outputs/
│   └── qualified_leads.json  # Generated results
└── README.md
```

---

## 🧠 How It Works

1. Each lead's profile is formatted and sent to **GPT-4o-mini** via the OpenAI API
2. A structured system prompt instructs the model to act as a B2B sales qualification expert
3. The model returns a strict JSON response with score, tier, reasoning, and next action
4. Results are printed to the console and saved to `outputs/qualified_leads.json`

---

## 💡 Use Cases

- Qualify leads from CRM exports before sales calls
- Automate SDR triage for high-volume inbound pipelines
- Integrate into Make.com / n8n workflows as a Python step
- Build into a Streamlit dashboard for your sales team

---

## 📦 Tech Stack

- **Python 3.10+**
- **OpenAI API** (GPT-4o-mini)
- **JSON** for structured AI output

---

*Built by [GeorgeTsakiris-Ai](https://github.com/GeorgeTsakiris-Ai) — AI Systems Developer*

# AI Hiring & Talent Intelligence System

> A virtual AI hiring panel built with **CrewAI** and **OpenAI** that simulates how a real hiring committee evaluates candidates — from multiple professional perspectives — and produces a transparent, explainable hiring decision.

---

## What This Project Is

Most AI hiring tools are resume parsers or ranking chatbots. This is neither.

This system assembles **five specialist AI agents**, each with a distinct professional identity and a single responsibility. They work in a strict sequential pipeline — like a real hiring committee passing a dossier from one expert to the next — and the final agent synthesizes everything into a defensible hire or no-hire decision with full written justification.

### This project is NOT:
- A resume parser
- A chatbot that ranks candidates
- A keyword matcher

### This project IS:
- A virtual AI hiring panel with multiple independent professional perspectives
- A structured pipeline where each agent trusts and builds on the previous agent's output
- An explainable, transparent system whose decisions can be understood and defended by HR, legal, and executive stakeholders

---

## System Overview

### Input
| Input | Format | Required |
|---|---|---|
| Candidate Resume | PDF or TXT file, or pasted text | Yes |
| Job Description | TXT file or pasted text | Yes |
| Company Values | TXT file or pasted text | No (optional) |

### Output
A complete **Hiring Decision Report** containing:
- Structured candidate profile
- Skill match scorecard (0–100)
- Critical skill gaps
- Bias & fairness audit with corrections
- Targeted interview questions with scoring rubrics
- Final **HIRE / NO-HIRE / CONDITIONAL HIRE** recommendation
- Full written justification of the decision

---

## The 5-Agent Pipeline

```
Candidate Resume + Job Description
            │
            ▼
┌─────────────────────────────────────┐
│  1. Resume Analysis Agent           │
│     Role: Senior Resume Analyst     │
│     → Extracts structured facts     │
│     → Maps career trajectory        │
│     → Flags gaps & inconsistencies  │
└──────────────────┬──────────────────┘
                   │
                   ▼
┌─────────────────────────────────────┐
│  2. Skill Evaluation Agent          │
│     Role: Technical Skill Assessor  │
│     → Matches skills to JD needs    │
│     → Scores skill depth 0–100      │
│     → Identifies critical gaps      │
└──────────────────┬──────────────────┘
                   │
                   ▼
┌─────────────────────────────────────┐
│  3. Bias & Fairness Agent           │
│     Role: Ethical AI Auditor        │
│     → Audits all prior outputs      │
│     → Corrects biased language      │
│     → Adjusts skewed scores         │
│     → Issues Fairness Certificate   │
└──────────────────┬──────────────────┘
                   │
                   ▼
┌─────────────────────────────────────┐
│  4. Interview Design Agent          │
│     Role: Assessment Architect      │
│     → Designs targeted questions    │
│     → Technical + Behavioural +     │
│       Situational question sets     │
│     → Produces scoring rubrics      │
└──────────────────┬──────────────────┘
                   │
                   ▼
┌─────────────────────────────────────┐
│  5. Hiring Manager Agent            │
│     Role: Senior Decision Authority │
│     → Synthesizes all reports       │
│     → Weighs strengths vs risks     │
│     → Issues final recommendation   │
│     → Writes plain-language         │
│       justification                 │
└──────────────────┬──────────────────┘
                   │
                   ▼
         Final Hiring Report
```

Each agent has a unique professional backstory, a clear single responsibility, and is explicitly prevented from delegating to other agents. No agent can skip ahead or bypass the pipeline.

---

## Agent Details

### 1. Resume Analysis Agent
**Role:** Senior Resume Analyst & Candidate Profiler

Reads the raw resume and produces a clean, structured, fact-only candidate profile. Does not evaluate or score — only extracts. Captures education history, full work experience, skills inventory, career progression, seniority level, employment gaps, and any inconsistencies or red flags in the resume itself.

**Output:** Structured Candidate Profile Report

---

### 2. Skill Evaluation Agent
**Role:** Technical Skill Assessor & Job Fit Analyst

Takes the candidate profile and the job description and performs a rigorous skill matching analysis. Every claimed skill is evaluated against actual evidence of how it was used, not just that it was listed. Assigns a depth rating (beginner / intermediate / expert) to each skill and produces an overall Skill Match Score from 0 to 100.

**Output:** Skill Evaluation Report with Skill Match Score and gap analysis

---

### 3. Bias & Fairness Agent
**Role:** Ethical AI Auditor & Hiring Bias Specialist

The most important agent in the system for enterprise use. Reviews all prior agent outputs for unconscious bias — in language, framing, score weighting, or assumptions — related to gender, age, ethnicity, educational institution prestige, non-linear career paths, or employment gaps that may reflect caregiving. Corrects biased language, adjusts unfair scores with written justification, and issues a Fairness Certification statement. Every change is documented so the evaluation is legally defensible.

**Output:** Bias & Fairness Audit Report with Bias Risk Level (LOW / MEDIUM / HIGH)

---

### 4. Interview Design Agent
**Role:** Strategic Interview Designer & Assessment Architect

Uses the candidate's specific profile, skill gaps, and bias-corrected analysis to design a fully structured interview plan. Generic questions are not permitted — every question is mapped to a specific competency or gap identified in prior reports. Produces three question types (technical, behavioural STAR-format, and situational) each with a three-tier scoring rubric (Strong / Average / Weak answer descriptions).

**Output:** Structured Interview Plan with evaluation rubrics and interviewer guidance notes

---

### 5. Hiring Manager Agent
**Role:** Senior Hiring Manager & Final Decision Authority

Acts as a senior VP of Engineering reading a complete hiring dossier. Does not rubber-stamp prior agents — critically interrogates their reasoning. Weighs the candidate's strengths against identified risks, applies business context, and issues a final recommendation: **HIRE**, **NO-HIRE**, or **CONDITIONAL HIRE** (with specific conditions stated). Writes the decision justification in plain language accessible to HR, legal, and executive leadership.

**Output:** Final Hiring Decision Report

---

## Project Structure

```
hiring_crew/
├── .env                          ← API keys 
 copy and rename to .env
├── pyproject.toml                ← Project metadata and dependencies
├── requirements.txt              ← pip-installable dependencies
└── src/
    └── hiring_crew/
        ├── __init__.py           ← Exports HiringCrew for CrewAI CLI
        ├── main.py               ← Interactive CLI entry point
        ├── crew.py               ← Agent, Task, and Crew definitions
        └── config/
            ├── agents.yaml       ← Role, Goal, Backstory for all 5 agents
            └── tasks.yaml        ← Task descriptions and expected outputs
```

---

## Prerequisites

- Python **3.10 – 3.12** (3.13 is not yet supported by CrewAI)
- An **OpenAI API key** — get one at [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- pip or uv package manager

---

## Installation

### Step 1 — Clone or download the project

```bash
git clone https://github.com/your-username/hiring-crew.git
cd hiring_crew
```

### Step 2 — Create and activate a virtual environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install "crewai[tools]" litellm python-dotenv PyPDF2
```

Or install everything from requirements.txt:

```bash
pip install -r requirements.txt
```

### Step 4 — Set up your API key

Copy the example env file and add your key:

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Open `.env` and fill in your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

Optional — change the model (default is `gpt-4o`):

```
OPENAI_MODEL=gpt-4o-mini
```

---

## Running the Project

### Using the CrewAI CLI (recommended)

```bash
crewai run
```

### Using Python directly

```bash
python src/hiring_crew/main.py
```

Both commands launch the same interactive terminal session.

---

## Interactive CLI Walkthrough

When you run the project, you will be guided through three steps:

```
==============================================================
   AI HIRING & TALENT INTELLIGENCE SYSTEM
   OpenAI + CrewAI  |  Virtual Hiring Panel
==============================================================

  Press ENTER to begin...

--------------------------------------------------------------
  STEP 1 OF 3 — CANDIDATE RESUME
--------------------------------------------------------------
  [1] Enter the path to your resume file (.pdf or .txt)
  [2] Paste the resume text directly into the terminal

  Your choice (1 or 2): 1
  Resume file path: D:\resumes\john_smith.pdf
  [OK] Resume loaded from: john_smith.pdf

--------------------------------------------------------------
  STEP 2 OF 3 — JOB DESCRIPTION
--------------------------------------------------------------
  [1] Enter the path to a job description file (.txt)
  [2] Paste the job description text directly into the terminal

  Your choice (1 or 2): 2
  Paste the job description below...
  [type or paste, then type END on a new line]

--------------------------------------------------------------
  STEP 3 OF 3 — COMPANY VALUES  (optional)
--------------------------------------------------------------
  [1] File path  [2] Paste text  [3] Skip

==============================================================
  READY TO RUN — SUMMARY
==============================================================
  Resume       : 4933 characters loaded
  Job Desc     : 502 characters loaded
  Company Val. : not provided (skipped)

  Start evaluation? (yes / no): yes

  → 5 agents run sequentially (~1–3 minutes)
  → Final Hiring Decision Report is printed
  → Save report to file? (yes / no):
```

Reports are saved to the `output/` directory with a timestamp in the filename, e.g. `output/hiring_report_20250223_143021.txt`.

---

## Configuration

### Changing the LLM model

Edit your `.env` file:

```
# Default — best quality
OPENAI_MODEL=gpt-4o

# Faster and cheaper
OPENAI_MODEL=gpt-4o-mini

# Older but widely available
OPENAI_MODEL=gpt-4-turbo
```

### Customising agent behaviour

All agent personalities are defined in `src/hiring_crew/config/agents.yaml`. Each agent has three fields:

```yaml
resume_analysis_agent:
  role: >
    Senior Resume Analyst & Candidate Profiler
  goal: >
    Thoroughly extract, structure, and interpret...
  backstory: >
    You spent 12 years as a senior technical recruiter...
```

You can edit the `role`, `goal`, and `backstory` of any agent to adjust its behaviour, tone, or focus area without touching any Python code.

### Customising task instructions

All task prompts and expected output formats are defined in `src/hiring_crew/config/tasks.yaml`. Each task specifies exactly what the agent must do and what format the output must take. These can be edited to add new evaluation criteria, change output structure, or adjust the depth of analysis.

---

## Output Report Structure

The final report produced by the Hiring Manager Agent contains:

| Section | Description |
|---|---|
| Executive Summary | 3–4 sentence overview of candidate, role, and recommendation |
| Candidate Scorecard | Dimensional scores with justification per dimension |
| Strengths Summary | Top strengths with evidence from the resume |
| Weaknesses & Risk Flags | Top risks with evidence and severity rating |
| Final Recommendation | **HIRE / NO-HIRE / CONDITIONAL HIRE** |
| Decision Justification | 3+ paragraphs of plain-language reasoning |
| Conditions | Stated if CONDITIONAL HIRE |
| Future Consideration | Guidance if NO-HIRE |
| Next Steps | Action items for the hiring team |
| Interview Plan | Full question bank with rubrics (from Interview Design Agent) |
| Fairness Certificate | Bias audit summary (from Bias & Fairness Agent) |

---

## Supported Resume Formats

| Format | How to provide |
|---|---|
| PDF | Enter the full file path when prompted |
| TXT | Enter the full file path when prompted |
| Any format | Copy-paste the text directly into the terminal |

> **Note:** PDF parsing requires `PyPDF2`. Install with `pip install PyPDF2`. If PyPDF2 is not installed, you can still paste the resume text directly.

---

## Dependencies

| Package | Purpose |
|---|---|
| `crewai[tools]` | Multi-agent orchestration framework |
| `litellm` | LLM provider routing (required by CrewAI) |
| `python-dotenv` | Loads `.env` file into environment variables |
| `PyPDF2` | PDF text extraction for resume parsing |

---

## Troubleshooting

### `OPENAI_API_KEY is required`
Your `.env` file is missing or the key is not set correctly. Ensure `.env` exists in the project root and contains `OPENAI_API_KEY=your_key_here`. Make sure there are no spaces around the `=` sign.

### `Fallback to LiteLLM is not available`
LiteLLM is not installed. Run:
```bash
pip install litellm
```

### `ImportError: cannot import name 'HiringCrew'`
The `__init__.py` file is missing or incorrect. It must contain:
```python
from hiring_crew.crew import HiringCrew
__all__ = ["HiringCrew"]
```

### `from hiring_crew.main import run` — ImportError
Your `main.py` must define a `run()` function at the module level. The CrewAI CLI specifically calls this function when you run `crewai run`.

### PDF loads but produces garbled text
Some PDFs use image-based pages rather than text layers. In this case, paste the resume text directly using option `[2]` in the CLI prompt.

### Agents produce very short or low-quality outputs
This usually means the model being used is not powerful enough for complex agentic reasoning. Switch to `gpt-4o` in your `.env`:
```
OPENAI_MODEL=gpt-4o
```

---

## Why the Bias & Fairness Agent Matters

Most AI hiring tools introduce or amplify bias without the user knowing. This system treats fairness as a first-class requirement, not an afterthought. The Bias & Fairness Agent:

- Reviews every prior output for biased language, framing, and scoring
- Flags employment gaps that may be parental leave or caregiving
- Challenges university prestige as a proxy for competence
- Checks the job description itself for exclusionary language
- Documents every intervention so the process is auditable
- Issues a Bias Risk Level rating (LOW / MEDIUM / HIGH)

This makes the system suitable for enterprise environments where hiring decisions must comply with EEOC guidelines, the EU AI Act, and similar regulatory frameworks.

---



## Author
### ATIQ UR REHMAN.

Built as a demonstration of multi-agent AI systems for enterprise HR automation using the CrewAI framework.
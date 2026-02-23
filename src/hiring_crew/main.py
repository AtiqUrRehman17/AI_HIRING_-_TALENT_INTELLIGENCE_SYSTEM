import sys
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

from hiring_crew.crew import HiringCrew


# ─────────────────────────────────────────────────────────────────────────────
# I/O Utilities
# ─────────────────────────────────────────────────────────────────────────────

def read_text_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def read_pdf(path: str) -> str:
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    except ImportError:
        print(
            "\n[WARNING] PyPDF2 not installed — cannot parse PDF.\n"
            "          Install it: pip install PyPDF2\n"
            "          Please provide a .txt file instead.\n"
        )
        return None


def load_file(path: str) -> str:
    """Load a .pdf or .txt file and return its text content."""
    p = Path(path.strip())
    if not p.exists():
        return None
    if p.suffix.lower() == ".pdf":
        return read_pdf(str(p))
    return read_text_file(str(p))


def save_report(report: str, output_dir: str = "output") -> str:
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = f"{output_dir}/hiring_report_{timestamp}.txt"
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report)
    return filepath


def divider(char="=", width=62):
    print(char * width)


def banner():
    divider()
    print("   AI HIRING & TALENT INTELLIGENCE SYSTEM")
    print("   OpenAI + CrewAI  |  Virtual Hiring Panel")
    divider()
    print()


# ─────────────────────────────────────────────────────────────────────────────
# Interactive Input Collection
# ─────────────────────────────────────────────────────────────────────────────

def collect_resume() -> str:
    divider("-")
    print("  STEP 1 OF 3 — CANDIDATE RESUME")
    divider("-")
    print()
    print("  Options:")
    print("  [1] Enter the path to your resume file (.pdf or .txt)")
    print("  [2] Paste the resume text directly into the terminal")
    print()

    while True:
        choice = input("  Your choice (1 or 2): ").strip()

        if choice == "1":
            while True:
                path = input("\n  Resume file path: ").strip().strip('"').strip("'")
                if not path:
                    print("  [!] Path cannot be empty. Try again.")
                    continue
                text = load_file(path)
                if text is None:
                    print(f"  [!] File not found or could not be read: {path}")
                    print("      Please check the path and try again.")
                    continue
                if not text.strip():
                    print("  [!] File appears to be empty. Try again.")
                    continue
                print(f"\n  [OK] Resume loaded from: {Path(path).name}")
                return text

        elif choice == "2":
            print()
            print("  Paste your resume text below.")
            print("  When finished, press ENTER on a new line, then type END and press ENTER.")
            print()
            lines = []
            while True:
                line = input()
                if line.strip().upper() == "END":
                    break
                lines.append(line)
            text = "\n".join(lines).strip()
            if not text:
                print("  [!] No text entered. Please try again.")
                continue
            print(f"\n  [OK] Resume text received ({len(text)} characters).")
            return text

        else:
            print("  [!] Please enter 1 or 2.")


def collect_job_description() -> str:
    print()
    divider("-")
    print("  STEP 2 OF 3 — JOB DESCRIPTION")
    divider("-")
    print()
    print("  Options:")
    print("  [1] Enter the path to a job description file (.txt)")
    print("  [2] Paste the job description text directly into the terminal")
    print()

    while True:
        choice = input("  Your choice (1 or 2): ").strip()

        if choice == "1":
            while True:
                path = input("\n  Job description file path: ").strip().strip('"').strip("'")
                if not path:
                    print("  [!] Path cannot be empty. Try again.")
                    continue
                text = load_file(path)
                if text is None:
                    print(f"  [!] File not found: {path}")
                    continue
                if not text.strip():
                    print("  [!] File appears to be empty. Try again.")
                    continue
                print(f"\n  [OK] Job description loaded from: {Path(path).name}")
                return text

        elif choice == "2":
            print()
            print("  Paste the job description below.")
            print("  When finished, press ENTER on a new line, then type END and press ENTER.")
            print()
            lines = []
            while True:
                line = input()
                if line.strip().upper() == "END":
                    break
                lines.append(line)
            text = "\n".join(lines).strip()
            if not text:
                print("  [!] No text entered. Please try again.")
                continue
            print(f"\n  [OK] Job description received ({len(text)} characters).")
            return text

        else:
            print("  [!] Please enter 1 or 2.")


def collect_company_values() -> str:
    print()
    divider("-")
    print("  STEP 3 OF 3 — COMPANY VALUES  (optional)")
    divider("-")
    print()
    print("  Company values help the Hiring Manager Agent assess cultural fit.")
    print()
    print("  Options:")
    print("  [1] Enter the path to a company values file (.txt)")
    print("  [2] Paste company values text directly")
    print("  [3] Skip this step")
    print()

    while True:
        choice = input("  Your choice (1, 2, or 3): ").strip()

        if choice == "1":
            while True:
                path = input("\n  Company values file path: ").strip().strip('"').strip("'")
                if not path:
                    print("  [!] Path cannot be empty. Try again.")
                    continue
                text = load_file(path)
                if text is None:
                    print(f"  [!] File not found: {path}")
                    continue
                print(f"\n  [OK] Company values loaded from: {Path(path).name}")
                return text

        elif choice == "2":
            print()
            print("  Paste company values below.")
            print("  When finished, type END on a new line and press ENTER.")
            print()
            lines = []
            while True:
                line = input()
                if line.strip().upper() == "END":
                    break
                lines.append(line)
            text = "\n".join(lines).strip()
            if not text:
                print("  [!] No text entered. Skipping company values.")
                return ""
            print(f"\n  [OK] Company values received ({len(text)} characters).")
            return text

        elif choice == "3":
            print("\n  [OK] Company values skipped.")
            return ""

        else:
            print("  [!] Please enter 1, 2, or 3.")


def confirm_and_run(resume_text: str, job_description: str, company_values: str) -> bool:
    print()
    divider()
    print("  READY TO RUN — SUMMARY")
    divider()
    print(f"  Resume       : {len(resume_text)} characters loaded")
    print(f"  Job Desc     : {len(job_description)} characters loaded")
    cv_status = f"{len(company_values)} characters loaded" if company_values else "not provided (skipped)"
    print(f"  Company Val. : {cv_status}")
    print()
    print("  The AI Hiring Panel will now evaluate this candidate.")
    print("  This may take 1-3 minutes depending on OpenAI response times.")
    print()

    while True:
        confirm = input("  Start evaluation? (yes / no): ").strip().lower()
        if confirm in ("yes", "y"):
            return True
        elif confirm in ("no", "n"):
            print("\n  Evaluation cancelled.")
            return False
        else:
            print("  [!] Please type yes or no.")


# ─────────────────────────────────────────────────────────────────────────────
# Core execution
# ─────────────────────────────────────────────────────────────────────────────

def execute():
    banner()
    print("  Welcome! This system will evaluate a candidate using a")
    print("  5-agent AI hiring panel and produce a full hiring report.")
    print()
    print("  You will be asked to provide:")
    print("  1. The candidate's resume (PDF, TXT, or pasted text)")
    print("  2. The job description (file or pasted text)")
    print("  3. Company values — optional (file or pasted text)")
    print()
    input("  Press ENTER to begin...")

    resume_text     = collect_resume()
    job_description = collect_job_description()
    company_values  = collect_company_values()

    if not confirm_and_run(resume_text, job_description, company_values):
        sys.exit(0)

    print()
    divider()
    print("  RUNNING AI HIRING PANEL")
    divider()
    print()
    print("  Agents running in sequence:")
    print("  [1/5] Resume Analysis Agent")
    print("  [2/5] Skill Evaluation Agent")
    print("  [3/5] Bias & Fairness Agent")
    print("  [4/5] Interview Design Agent")
    print("  [5/5] Hiring Manager Agent")
    print()

    try:
        result = HiringCrew().crew().kickoff(inputs={
            "resume_text":     resume_text,
            "job_description": job_description,
            "company_values":  company_values,
        })
    except EnvironmentError as e:
        print(f"\n[ERROR] {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Crew execution failed: {e}")
        raise

    final_report = str(result)

    print()
    divider()
    print("  FINAL HIRING DECISION REPORT")
    divider()
    print()
    print(final_report)

    print()
    divider("-")
    save_choice = input("  Save report to file? (yes / no): ").strip().lower()
    if save_choice in ("yes", "y"):
        saved_path = save_report(final_report, output_dir="output")
        print(f"\n  [OK] Report saved to: {saved_path}")
    else:
        print("\n  [OK] Report not saved.")

    print()
    divider()
    print("  Evaluation complete. Thank you for using the AI Hiring Panel.")
    divider()
    print()


# ─────────────────────────────────────────────────────────────────────────────
# Entry points
# ─────────────────────────────────────────────────────────────────────────────

def run():
    """Called by: crewai run"""
    execute()


def main():
    """Called by: python main.py"""
    execute()


if __name__ == "__main__":
    main()
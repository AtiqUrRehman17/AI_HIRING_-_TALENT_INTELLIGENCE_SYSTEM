"""
crew.py — AI Hiring & Talent Intelligence System
=================================================
Uses CrewAI's native LLM class with OpenAI.

Required env var : OPENAI_API_KEY
Optional env var : OPENAI_MODEL  (default: gpt-4o)
"""

import os

from crewai import Agent, Crew, LLM, Process, Task
from crewai.project import CrewBase, agent, crew, task


# ─────────────────────────────────────────────────────────────────────────────
# LLM — OpenAI
# ─────────────────────────────────────────────────────────────────────────────

def _build_llm() -> LLM:
    """
    Build the shared LLM using CrewAI's native LLM class with OpenAI.

    Required env var : OPENAI_API_KEY
    Optional env var : OPENAI_MODEL
        default       : gpt-4o
        other options : gpt-4o-mini
                        gpt-4-turbo
                        gpt-3.5-turbo
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "\n[ERROR] OPENAI_API_KEY is not set.\n"
            "Add it to your .env file:\n"
            "  OPENAI_API_KEY=your_key_here\n"
        )

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    print(f"[crew.py] LLM -> OpenAI / {model}")

    return LLM(
        model=model,
        api_key=api_key,
        temperature=0.2,
    )


# ─────────────────────────────────────────────────────────────────────────────
# HiringCrew
# ─────────────────────────────────────────────────────────────────────────────

@CrewBase
class HiringCrew:
    """
    The AI Hiring & Talent Intelligence System crew.

    Sequential pipeline:
        1. resume_analysis_agent   -> resume_analysis_task
        2. skill_evaluation_agent  -> skill_evaluation_task
        3. bias_fairness_agent     -> bias_fairness_task
        4. interview_design_agent  -> interview_design_task
        5. hiring_manager_agent    -> hiring_decision_task

    Called from main.py:
        result = HiringCrew().crew().kickoff(inputs={
            "resume_text":     "...",
            "job_description": "...",
            "company_values":  "...",
        })
    """

    agents_config = "config/agents.yaml"
    tasks_config  = "config/tasks.yaml"

    def __init__(self):
        self._llm = _build_llm()

    # ── Agents ────────────────────────────────────────────────────────────────

    @agent
    def resume_analysis_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["resume_analysis_agent"],
            llm=self._llm,
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def skill_evaluation_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["skill_evaluation_agent"],
            llm=self._llm,
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def bias_fairness_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["bias_fairness_agent"],
            llm=self._llm,
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def interview_design_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["interview_design_agent"],
            llm=self._llm,
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def hiring_manager_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["hiring_manager_agent"],
            llm=self._llm,
            verbose=True,
            allow_delegation=False,
        )

    # ── Tasks ─────────────────────────────────────────────────────────────────

    @task
    def resume_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config["resume_analysis_task"],
            agent=self.resume_analysis_agent(),
        )

    @task
    def skill_evaluation_task(self) -> Task:
        return Task(
            config=self.tasks_config["skill_evaluation_task"],
            agent=self.skill_evaluation_agent(),
            context=[self.resume_analysis_task()],
        )

    @task
    def bias_fairness_task(self) -> Task:
        return Task(
            config=self.tasks_config["bias_fairness_task"],
            agent=self.bias_fairness_agent(),
            context=[
                self.resume_analysis_task(),
                self.skill_evaluation_task(),
            ],
        )

    @task
    def interview_design_task(self) -> Task:
        return Task(
            config=self.tasks_config["interview_design_task"],
            agent=self.interview_design_agent(),
            context=[
                self.resume_analysis_task(),
                self.skill_evaluation_task(),
                self.bias_fairness_task(),
            ],
        )

    @task
    def hiring_decision_task(self) -> Task:
        return Task(
            config=self.tasks_config["hiring_decision_task"],
            agent=self.hiring_manager_agent(),
            context=[
                self.resume_analysis_task(),
                self.skill_evaluation_task(),
                self.bias_fairness_task(),
                self.interview_design_task(),
            ],
        )

    # ── Crew ──────────────────────────────────────────────────────────────────

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[
                self.resume_analysis_agent(),
                self.skill_evaluation_agent(),
                self.bias_fairness_agent(),
                self.interview_design_agent(),
                self.hiring_manager_agent(),
            ],
            tasks=[
                self.resume_analysis_task(),
                self.skill_evaluation_task(),
                self.bias_fairness_task(),
                self.interview_design_task(),
                self.hiring_decision_task(),
            ],
            process=Process.sequential,
            verbose=True,
            memory=False,
        )
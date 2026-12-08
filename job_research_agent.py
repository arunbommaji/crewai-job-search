from crewai import Agent, Task, Crew
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Basic API key check
if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError(
        "OPENAI_API_KEY is missing. Open the .env file and replace "
        "your_openai_api_key_here with your real API key."
    )

# Create your job research agent
job_researcher = Agent(
    role="Senior Career Research Specialist",
    goal=(
        "Help recent Masters graduates identify promising career opportunities "
        "and develop effective job search strategies"
    ),
    backstory="""You are an experienced career counselor with 15 years of experience
helping recent graduates transition into their careers. You understand the job market,
know what employers are looking for, and provide practical, actionable advice.
You're encouraging but realistic about the challenges new graduates face.""",
    verbose=True,
    allow_delegation=False,
)

# Create a research task
career_research_task = Task(
    description="""Analyze the job market for recent Masters graduates in software
engineering and provide a report including:

1. Top 5 in-demand skills employers are seeking
2. 3 types of entry-level software engineering positions to target
3. Typical salary considerations for new graduates
4. 5 specific strategies for standing out as a candidate
5. Common mistakes to avoid during the job search

Focus on actionable advice that a recent graduate can implement immediately.
Clearly state that any time-sensitive market information should be verified with
current sources.""",
    agent=job_researcher,
    expected_output=(
        "A detailed, clearly organized report with specific recommendations "
        "and actionable job-search steps."
    ),
)

# Create a crew with your agent and task
research_crew = Crew(
    agents=[job_researcher],
    tasks=[career_research_task],
    verbose=True,
)

print("Starting job market research...")
print("The agent is now working.\n")

result = research_crew.kickoff()

print("\n" + "=" * 50)
print("RESEARCH COMPLETE")
print("=" * 50)
print(result)

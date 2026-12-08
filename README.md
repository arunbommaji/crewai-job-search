# CrewAI Job Search Agent

This project follows the InternPro lesson **"Your First Job Search Agent"** and creates
a simple CrewAI career-research agent.

## Files

- `job_research_agent.py` — main CrewAI code
- `.env.example` — API-key template
- `requirements.txt` — Python packages
- `.gitignore` — keeps your real `.env` file and local environment out of Git

## Run it on a Mac in VS Code

### 1. Open the folder in VS Code

Unzip the project, then in VS Code choose:

**File → Open Folder → crewai-job-search**

### 2. Open the VS Code terminal

Use:

**Terminal → New Terminal**

### 3. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install the packages

```bash
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

CrewAI's current documentation also recommends `uv` for new projects, but this
small lesson project can be run with a normal Python virtual environment.

### 5. Create your `.env` file

Run:

```bash
cp .env.example .env
```

Open `.env` and replace:

```text
your_openai_api_key_here
```

with your actual OpenAI API key.

**Important:** Do not send anyone a screenshot with the full API key visible.

### 6. Run the agent

```bash
python3 job_research_agent.py
```

You should see CrewAI logs followed by a section like:

```text
==================================================
RESEARCH COMPLETE
==================================================
```

and the generated career-research report.

## Best screenshots for your InternPro application

Take these only after the program runs successfully:

1. **Screenshot 1:** VS Code with `job_research_agent.py` open, showing the Agent and Task.
2. **Screenshot 2:** The terminal showing `RESEARCH COMPLETE` and part of the generated report.

Do **not** include your `.env` file or API key in either screenshot.

## If you get an error

Copy the full terminal error into ChatGPT. Do not include your API key.

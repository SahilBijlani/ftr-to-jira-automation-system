# FTR → Jira Automation (LangChain Agent)

## 1. Problem Statement

In many organizations, **Functional / Technical Requirement (FTR) documents** are written in Confluence as plain text or structured content. Translating these requirements into **Jira stories** is:

* Manual
* Error‑prone
* Time‑consuming
* Inconsistent across teams

### Core Problem

> How can we **automatically convert FTR requirements into well‑structured Jira stories** with correct story points, titles, and descriptions — **without manual effort**?

---

## 2. Solution Overview

This project implements an **Autonomous AI Agent** that:

1. Fetches the latest FTR from **Confluence**
2. Parses features and requirements
3. Converts each requirement into a **Jira Story**
4. Assigns valid **story points**
5. Creates stories directly in **Jira**

All of this is driven by:

* A **ReAct‑based LangChain Agent**
* A **local LLM (Mistral via Ollama)**
* Strict **schemas** to enforce correctness

---

## 3. High‑Level Architecture

```
┌──────────────┐
│ Confluence   │
│  (FTR Page)  │
└──────┬───────┘
       │ REST API
       ▼
┌──────────────┐
│ fetch_latest │  ← LangChain Tool
│ _ftr()       │
└──────┬───────┘
       │ HTML/Text
       ▼
┌──────────────┐
│ LLM (Ollama) │  ← Reasoning + Planning
│  Mistral     │
└──────┬───────┘
       │ Structured JSON
       ▼
┌──────────────┐
│ create_jira  │  ← LangChain Tool
│ _story()     │
└──────┬───────┘
       │ REST API
       ▼
┌──────────────┐
│ Jira         │
│  Stories     │
└──────────────┘
```

---

## 4. Core Concepts Used

### 4.1 Agent (Why an Agent?)

A **LangChain Agent** is used instead of a simple script because:

* The number of requirements is unknown
* The agent must **decide** how many stories to create
* The agent must **repeat tool usage** until all requirements are processed

The agent follows the **ReAct pattern**:

```
Thought → Action → Observation → Thought → ... → Final Answer
```

This allows:

* Controlled reasoning
* Deterministic tool usage
* Debuggable execution

---

### 4.2 LLM (Why Mistral + Ollama?)

* Runs **locally** (no OpenAI dependency)
* Fast enough for iterative tool calls
* Deterministic when temperature = 0

Used for:

* Understanding FTR text
* Extracting requirements
* Writing human‑readable Jira stories

---

### 4.3 Tools (Why Tools?)

Tools are the **only way** the agent can interact with the real world.

This project defines two tools:

1. `fetch_latest_ftr`
2. `create_jira_story`

The agent **cannot** access Jira or Confluence directly — only via tools.

---

Example Stories
Story points are a relative unit of effort used in Agile (Scrum) to estimate a user story.

Story	                     Story Points	                     Why
Change button text	              1	              Simple UI change
Validate login credentials	       3	              Backend logic + error handling
User registration flow	       5	              DB, validation, encryption
OAuth login (Google)	              8	              External APIs + edge cases

So when you assigned:
“User Login – Validate credentials” → 3 points

## 5. File‑by‑File Explanation

### 📁 app/config.py

**Purpose:** Centralized configuration

Contains:

* Confluence base URL, email, token, page ID
* Jira base URL, email, token, project key
* Story points custom field ID
* Ollama model name

Why important:

* No secrets hardcoded
* Easy environment switching

---

### 📁 app/schemas.py

**Purpose:** Data contracts / validation layer

Defines **what data is allowed** between:

* LLM → Tools
* Agent → Jira

Key schema:

* `JiraStoryInput`

  * title
  * description
  * story_points (1,2,3,5,8 only)

Why critical:

* Prevents malformed tool calls
* Stops partial / invalid Jira stories
* Makes LLM behavior deterministic

---

### 📁 app/tools.py

**Purpose:** Side‑effect execution

Contains:

#### 1. fetch_latest_ftr

* Calls Confluence REST API
* Fetches FTR using page ID
* Returns raw content

#### 2. create_jira_story

* Validated by `JiraStoryInput`
* Calls Jira REST API
* Creates ONE story per call

Important rule:

> Tools must do **zero reasoning** — only execution

---

### 📁 app/agent.py

**Purpose:** Brain of the system

Responsibilities:

* Defines system + user prompts
* Enforces strict ReAct format
* Controls iteration and stopping

Key features:

* `handle_parsing_errors=True`
* `max_iterations` guard
* Strict JSON enforcement

This is where:

* LLM reasoning happens
* Tools are orchestrated

---

### 📁 app/main.py

**Purpose:** Entry point

* Calls `run_agent()`
* Prints final output

Keeps execution simple:

```bash
python -m app.main
```

---

## 6. Prompt Design (Very Important)

### System Prompt

Defines **non‑negotiable rules**:

* Must use tools
* Must follow ReAct
* Must create one story per requirement

### User Prompt

Defines **goal only**, not behavior:

* "Fetch FTR and create Jira stories"

This separation avoids hallucinations.

---

## 7. Execution Flow (Step‑by‑Step)

1. User runs:

   ```bash
   python -m app.main
   ```

2. Agent starts

3. Agent calls:

   * `fetch_latest_ftr`

4. Agent parses requirements

5. For EACH requirement:

   * Agent calls `create_jira_story`

6. Jira stories are created

7. Agent stops with summary

---

## 8. Why This Design Works

| Problem             | Solution        |
| ------------------- | --------------- |
| Hallucinated fields | Schemas         |
| Broken JSON         | Strict ReAct    |
| Duplicate stories   | Agent reasoning |
| Hardcoded logic     | LLM planning    |
| Unsafe execution    | Tools           |

---

## 9. Commands Cheat Sheet

```bash
# Activate venv (if used)
source venv/bin/activate  # mac/linux
venv\Scripts\activate     # windows

# Run agent
python -m app.main

# Install dependencies
pip install -r requirements.txt
```

---

## 10. What This Project Demonstrates

* Autonomous AI agents
* Real‑world tool execution
* LangChain ReAct pattern
* Schema‑driven safety
* Jira + Confluence automation

This is **production‑grade agent architecture**, not a demo script.

---

## 11. Final Note

This project shows **how LLMs should be used in enterprise systems**:

> Not as chatbots — but as **controlled, tool‑driven agents**.

---

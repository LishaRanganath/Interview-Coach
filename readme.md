# AI Interview Coach

An AI-powered technical interview platform that conducts personalized software engineering interviews, evaluates responses, asks adaptive follow-up questions, and generates actionable feedback.

---

## Overview

**AI Interview Coach** is a full-stack application that simulates real technical interviews using Large Language Models (LLMs). Unlike a traditional chatbot, the platform behaves like an interviewer by:

- Dynamically selecting questions
- Evaluating responses against structured rubrics
- Asking context-aware follow-up questions
- Tracking user progress over time

The system is designed to help candidates prepare for **Software Engineering**, **Backend**, **Data Engineering**, and **AI Engineering** interviews while showcasing modern LLM engineering practices.

---

## Features

### 1. Interview Generation

- Select interview role:
  - Backend Engineer
  - Data Engineer
  - AI Engineer
  - Full Stack Engineer
- Choose difficulty:
  - Easy
  - Medium
  - Hard
- Dynamic question generation using GPT

### 2. AI Evaluation

Each response is evaluated across multiple dimensions:

| Dimension            | Description                        |
|----------------------|------------------------------------|
| Technical Accuracy   | Correctness of the answer          |
| Depth of Knowledge   | How deep the understanding goes    |
| Communication        | Clarity and structure of response  |
| Problem Solving      | Approach to breaking down problems |
| Completeness         | Coverage of all relevant aspects   |

**Example Output:**

```
Technical Accuracy     9/10
Communication          8/10
Depth                  7/10
Overall Score          8.3/10
```

### 3. Adaptive Follow-up Questions

Instead of asking unrelated questions, the interviewer generates context-aware follow-ups.

**Example:**

```
Q: Explain database indexing.
      ↓
Candidate: Indexes improve query speed.
      ↓
AI Follow-up: What are the trade-offs of adding too many indexes?
```

### 4. Personalized Feedback

After every interview the platform provides:

- Overall score
- Missing concepts
- Better sample answer
- Recommended topics to study
- Improvement suggestions

### 5. Interview History

Track:

- Previous interviews
- Scores
- Weak topics
- Progress over time

### 6. Dashboard

Visualize:

- Average interview score
- Topic-wise performance
- Frequently missed concepts
- Interview history

---

## Tech Stack

| Layer       | Technology                     |
|-------------|--------------------------------|
| Frontend    | React, TypeScript, TailwindCSS |
| Backend     | FastAPI, Python                |
| Database    | MySQL                          |
| AI          | OpenAI GPT API, Prompt Engineering |
| Deployment  | Docker, Render / AWS           |

---

## Architecture

```
                +-------------------+
                |   React Frontend  |
                +---------+---------+
                          |
                     REST API
                          |
                +---------v---------+
                |      FastAPI      |
                +---------+---------+
                          |
          +---------------+----------------+
          |                                |
+---------v---------+            +---------v---------+
|   OpenAI GPT API  |            |      MySQL        |
|                   |            |                   |
| • Question Gen    |            | • Interview Hist  |
| • Evaluation      |            | • Scores          |
| • Follow-ups     |            | • Analytics       |
+-------------------+            +-------------------+
```

---

## Example Workflow

```
Choose Role → Choose Difficulty → AI Generates Question
      ↓
Candidate Answers → AI Evaluates Response → AI Asks Follow-up
      ↓
Interview Ends → Performance Dashboard
```

---

## Future Enhancements

- 🎙️ Voice interviews using Whisper
- 🔊 Text-to-Speech interviewer
- 📚 RAG-powered evaluation using technical documentation
- 🏢 Company-specific interview modes (Google, Amazon, TikTok, OpenAI)
- 💻 Code editor with AI code review
- 🖥️ Live coding interviews
- 📄 Resume-aware interview generation
- 🧠 Behavioral interview mode
- 🤖 Multi-agent interviewer (Interviewer, Evaluator, Recruiter)

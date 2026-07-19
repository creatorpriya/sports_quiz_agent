# 🏆 AI-Powered Sports Quiz Generation Agent

## Overview

The **AI-Powered Sports Quiz Generation Agent** is an intelligent application that automatically generates engaging sports-related multiple-choice quizzes using **Retrieval-Augmented Generation (RAG)**.

The system combines:

* A local sports knowledge base
* Web search for recent sports information
* Google's Gemini Large Language Model (LLM)

This ensures that generated quizzes are both factually accurate and up-to-date.

---

## Features

* Select a sport (Cricket, Football, Tennis, Basketball, Badminton, etc.)
* Choose quiz difficulty (Easy, Medium, Hard)
* Generate 5 multiple-choice questions
* Four answer options (A, B, C, D)
* Correct answer with explanation
* Uses Retrieval-Augmented Generation (RAG)
* Retrieves sports facts from a local knowledge base
* Searches the web for recent sports information
* Produces diverse and accurate quiz questions

---

## Project Structure

```text
sports-quiz-agent/
│
├── data/
│   └── sports_facts.json
│
├── src/
│   ├── config.py
│   ├── database.py
│   ├── generator.py
│   └── search.py
│
├── test_db.py
├── test_search.py
├── test_generator.py
├── requirements.txt
├── .env
└── README.md
```

---

## Tech Stack

* Python 3.11
* Google Gemini API
* DuckDuckGo Search
* JSON
* ChromaDB (or Local Fallback Database)
* Retrieval-Augmented Generation (RAG)

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/sports-quiz-agent.git
cd sports-quiz-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Running the Project

### Test Local Database

```bash
python test_db.py
```

### Test Web Search

```bash
python test_search.py
```

### Test Quiz Generation

```bash
python test_generator.py
```

---

## Sample Output

```text
Sport: Cricket
Difficulty: Easy

Question:
Who scored the highest number of international centuries?

A. Ricky Ponting
B. Sachin Tendulkar
C. Virat Kohli
D. Brian Lara

Correct Answer:
B

Explanation:
Sachin Tendulkar scored 100 international centuries, the highest by any cricketer.
```

---

## Retrieval-Augmented Generation (RAG) Workflow

1. User selects a sport and difficulty level.
2. Sports facts are retrieved from the local knowledge base.
3. Recent information is collected using web search.
4. Retrieved context is combined into a prompt.
5. Gemini generates quiz questions grounded in the retrieved information.
6. Questions are returned with answer options and explanations.

---

## Key Components

### Sports Database

Stores curated sports facts and retrieves relevant information based on the selected sport.

### Web Search

Fetches recent sports updates to improve question freshness and relevance.

### Quiz Generator

Uses the Gemini model to generate multiple-choice quizzes using the retrieved context.

---

## Assignment Requirements Covered

* Sport selection
* Difficulty selection
* Retrieval-Augmented Generation (RAG)
* Local knowledge retrieval
* Web search integration
* AI-generated quiz questions
* Four answer options
* Correct answer
* Explanation
* Clean and modular code

---

## Future Improvements

* Interactive web dashboard
* Streamlit or Flask interface
* Score tracking
* User authentication
* Larger sports knowledge base
* Additional sports categories
* Quiz history
* Timed quiz mode

---

## Author

**Priya Kumari**

M.Sc. Computer Science

AI / Full Stack Developer

---

## License

This project was developed as part of an AI Product/Engineer Intern Assignment and is intended for educational and evaluation purposes.

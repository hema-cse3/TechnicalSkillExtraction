# Technical Skill Extraction from Interview Transcripts

## Project Overview

This project extracts technical skills from interview transcripts using Natural Language Processing (NLP).

The system identifies programming languages, frameworks, databases, cloud platforms, and DevOps tools mentioned in a transcript. It also handles misspellings and aliases to improve extraction accuracy.

---

## Objective

To automatically extract technical skills from interview transcripts and provide structured skill information.

---

## Technologies Used

* Python
* spaCy (NLP)
* RapidFuzz (Fuzzy Matching)
* Flask (REST API)
* JSON

---

## Features

* Extract technical skills from transcripts
* Detect programming languages, frameworks, databases, cloud platforms, and DevOps tools
* Handle misspellings (e.g., Pythn → Python)
* Handle aliases (e.g., JS → JavaScript)
* NLP preprocessing using spaCy
* REST API using Flask

---

## Project Structure

TechnicalSkillExtraction/

├── data/

│   └── transcript.txt

├── skills/

│   └── skills_database.json

├── aliases.py

├── extractor.py

├── app.py

├── api.py

├── requirements.txt

└── README.md

---

## Sample Input

I know Python, AWS and Docker.

## Sample Output

['Python', 'AWS', 'Docker']

---

## Installation

Install required packages:

pip install -r requirements.txt

---

## Running the Application

Run the main application:

python app.py

Run the Flask API:

python api.py

---

## API Endpoint

POST /extract

### Sample Request

{
"transcript": "I know Python, AWS and Docker"
}

### Sample Response

{
"skills": [
"Python",
"AWS",
"Docker"
]
}

---

## Test Cases

| Input                  | Output            |
| ---------------------- | ----------------- |
| I know Python and AWS  | Python, AWS       |
| I know Pythn and Dockr | Python, Docker    |
| I know JS and ReactJS  | JavaScript, React |

---

## Future Enhancements

* Support larger skill databases
* Use machine learning models for skill extraction
* Add web-based user interface
* Improve accuracy using advanced NLP techniques

---

## Conclusion

The project successfully extracts technical skills from interview transcripts using NLP, fuzzy matching, and alias handling. It provides accurate and structured skill information through both a Python application and a Flask API.

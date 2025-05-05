# Resume Analyzer with Job Matching

## Overview
This project extracts skills from a resume file (PDF or DOCX) and matches them with available job profiles. It is designed for recruitment automation and demonstrates concepts like file handling, regular expressions, exception handling.

## Features
- Reads resumes in PDF or DOCX format
- Extracts name, email, and skills using regex
- Matches candidate skills to job roles using string matching or cosine similarity
- Handles missing files and formatting errors gracefully

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Place your resume files in the project directory.

## Usage
- Run the main script:
  ```bash
  python main.py
  ```

## Files
- `main.py`: Main script to run the analyzer
- `resume_reader.py`: Reads and extracts info from resumes
- `skill_matcher.py`: Matches skills to job roles
- `job_roles.json`: Static list of job roles and required skills

## Author
Abdullah Bafageeh
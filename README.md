# Candidate Matching Engine

A Python-based candidate matching engine that compares job requirements with candidate skills and experience. Built as a foundation for exploring smarter, AI-assisted recruitment.

## Overview

This project simulates a basic recruitment matching process. Recruiters can specify required skills and minimum years of experience, and the application identifies candidates who meet those requirements.

The goal is to build a functional foundation using Python fundamentals before gradually introducing AI-powered matching capabilities.

## Current Features

- Candidate profiles represented using Python dictionaries.
- Multiple candidate records stored in a list.
- Recruiter input for required skills and minimum experience.
- Candidate filtering based on skills and experience.
- Input validation and error handling.
- Reusable functions for matching candidates and displaying results.
- Unit testing using Python's built-in `unittest` framework.

## Testing

The project currently includes **8 unit tests** covering:

- Successful candidate matching.
- No matching candidates.
- Minimum experience requirements.
- Missing required skills.
- Valid and invalid skills input.
- Valid and invalid experience input.

Run the test suite from the project root:

```bash
python -m unittest discover -s src -p "test_*.py" -v
```

## Technologies

- Python
- unittest

## Project Roadmap

**Version 1 – Python Fundamentals (Completed)**
- Build the basic candidate matching engine.
- Implement skill and experience filtering.
- Add input validation and error handling.
- Introduce automated unit testing.

**Version 2 – Code Quality and Improvements**
- Improve application structure.
- Expand test coverage.
- Introduce more robust data handling.

**Version 3 – AI-Powered Matching**
- Explore semantic matching and embeddings.
- Integrate Large Language Models (LLMs).
- Generate explanations for candidate recommendations.
- Explore smarter recruitment discovery workflows.

## Project Status

Version 1 completed. Future development will explore AI-assisted recruitment matching.

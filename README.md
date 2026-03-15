# AI Smart Code Reviewer

## Overview

This project demonstrates a lightweight AI assistant that reviews code snippets before human code review. The goal is to help developers improve code readability, structure, and maintainability earlier in the development workflow.

The tool accepts a code snippet and generates:
- Three improvement suggestions
- One positive note
- A refactoring suggestion

## Motivation

Code reviews often focus on style and maintainability issues that could be detected automatically. This assistant acts as a "pre-review" tool that helps developers catch common issues before submitting a pull request.

## Tech Stack

- Python
- Streamlit
- Prompt-based AI code review

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py

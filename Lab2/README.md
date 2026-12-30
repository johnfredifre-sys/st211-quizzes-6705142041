# Lab 2: Effective Test Cases

**Course:** 192-211 Automated Software Testing
**Student:** Zaw Ye Yint Htoo 
**Student ID:** 6705142041
**University:** Siam University

This lab covers AAA pattern, test independence, boundary values, descriptive names, positive and negative cases.

## Key Takeaway
Bugs tend to hide at the edges of a range, and each test should stand alone.

## Overview
- [`aaa-pattern/`](aaa-pattern/): Arrange, Act, Assert, and what to avoid
- [`test-independence/`](test-independence/): Shared state compared with fresh setup
- [`boundary-values/`](boundary-values/): Edges of the grading ranges
- [`descriptive-names/`](descriptive-names/): Test names that describe behavior
- [`positive-negative/`](positive-negative/): Valid and invalid input

## Directory Structure
```
Lab02-Effective-Test-Cases/
├── aaa-pattern/
├── test-independence/
├── boundary-values/
├── descriptive-names/
├── positive-negative/
```

## Run
Run from inside a subfolder:
```
cd aaa-pattern
python -m pytest -v
```

## Review Questions

**1. Why must tests be independent?**

So each gives the same result alone or in any order, and a failure points to its own cause rather than to another test.

**2. Scores are 0-100. Which boundaries do you test?**

-1, 0, 100 and 101, plus each grade threshold and the value just below it: 59/60, 69/70, 79/80.

**3. Positive vs negative testing?**

Positive tests check that valid input works. Negative tests check that invalid input is rejected.

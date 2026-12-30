# Lab 7: Code Coverage

**Course:** 192-211 Automated Software Testing
**Student:** Zaw Ye Yint Htoo  
**Student ID:** 6705142041
**University:** Siam University

This lab covers line and branch coverage, finding missed lines, `.coveragerc`, minimum threshold.

## Key Takeaway
Coverage shows what ran, not whether the result was checked.

## Overview
- [`run-coverage/`](run-coverage/): Partial tests, leaving gaps to find
- [`fill-the-gaps/`](fill-the-gaps/): Tests for the missed lines
- [`branch-coverage/`](branch-coverage/): Covering both outcomes of a condition
- [`coverage-config/`](coverage-config/): A .coveragerc with a minimum threshold

## Directory Structure
```
Lab07-Code-Coverage/
├── run-coverage/
├── fill-the-gaps/
├── branch-coverage/
├── coverage-config/
```

## Run
Run from inside a subfolder:
```
cd run-coverage
python -m pytest -v --cov=. --cov-report=term-missing
```

## Review Questions

**1. Line vs branch coverage?**

Line coverage checks that each line ran. Branch coverage checks that each path out of a condition was taken.

**2. Why can a test give coverage while testing nothing?**

Coverage records that code ran, not that the result was checked.

**3. What does --cov-fail-under do?**

It fails the run when coverage is below the threshold, so CI stops coverage from silently dropping.

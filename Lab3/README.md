# Lab 3: Assertions and Organization

**Course:** 192-211 Automated Software Testing
**Student:** Zaw Ye YInt Htoo  
**Student ID:** 6705142041
**University:** Siam University

This lab covers collection and float assertions, test classes, markers, skip/xfail, `pytest.ini`.

## Key Takeaway
Markers and shared config let one suite be run in different ways.

## Overview
- [`assertion-types/`](assertion-types/): Collections and floats
- [`test-classes/`](test-classes/): Grouping tests in a class
- [`custom-markers/`](custom-markers/): smoke, slow and regression markers
- [`skip-and-xfail/`](skip-and-xfail/): Skipped tests and expected failures
- [`pytest-ini/`](pytest-ini/): Project-wide configuration and strict markers

## Directory Structure
```
Lab03-Assertions-Organization/
├── assertion-types/
├── test-classes/
├── custom-markers/
├── skip-and-xfail/
├── pytest-ini/
```

## Run
Run from inside a subfolder:
```
cd assertion-types
python -m pytest -v
```

## Review Questions

**1. Why use pytest.approx for floats?**

Floating-point arithmetic is imprecise (0.1 + 0.2 is not exactly 0.3), so compare within a small tolerance.

**2. skip vs xfail?**

A skipped test never runs. An xfail test runs and is expected to fail; if it passes it is reported as XPASS.

**3. What does --strict-markers protect against?**

Misspelled or unregistered marker names, which become errors.

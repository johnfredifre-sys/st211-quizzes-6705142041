# Lab 4: Fixtures and Test Data

**Course:** 192-211 Automated Software Testing
**Student:** Zaw Ye Yint Htoo  
**Student ID:** 6705142041
**University:** Siam University

This lab covers fixtures, `yield` teardown, scope, `conftest.py`, factory fixtures.

## Key Takeaway
Fixtures keep setup in one place while each test still gets clean data.

## Overview
- [`first-fixture/`](first-fixture/): Reusable setup
- [`setup-teardown/`](setup-teardown/): Setup and cleanup with yield
- [`fixture-scope/`](fixture-scope/): Sharing one fixture across a module
- [`conftest-sharing/`](conftest-sharing/): Fixtures shared through conftest.py
- [`factory-fixtures/`](factory-fixtures/): A fixture that builds custom objects

## Directory Structure
```
Lab04-Fixtures-Test-Data/
├── first-fixture/
├── setup-teardown/
├── fixture-scope/
├── conftest-sharing/
├── factory-fixtures/
```

## Run
Run from inside a subfolder:
```
cd first-fixture
python -m pytest -v
```

## Review Questions

**1. What goes before and after yield?**

Before yield is setup. After yield is teardown.

**2. When use scope='session'?**

For expensive setup that can be safely shared for the whole run, such as read-only config or a database connection.

**3. Why does a factory fixture return a function?**

So each test can create as many objects as it needs, with its own values.

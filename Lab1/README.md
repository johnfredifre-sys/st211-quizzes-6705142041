# Lab 1: Testing Fundamentals

**Course:** 192-211 Automated Software Testing
**Student:** Aung Thet Khine  
**Student ID:** 6705142032
**University:** Siam University

This lab covers pytest discovery, plain `assert`, reading output, `pytest.raises`.

## Key Takeaway
A test arranges data, acts once, then checks the result.

## Overview
- [`first-test/`](first-test/): Writing and discovering simple tests
- [`test-results/`](test-results/): Reading output and showing print statements
- [`real-function/`](real-function/): Testing a calculator module
- [`failures-and-exceptions/`](failures-and-exceptions/): Fixing a failed assertion and testing exceptions

## Directory Structure
```
Lab01-Testing-Fundamentals/
├── first-test/
├── test-results/
├── real-function/
├── failures-and-exceptions/
```

## Run
Run from inside a subfolder:
```
cd first-test
python -m pytest -v
```

## Review Questions

**1. What naming rule must a test function follow?**

Its name starts with test_, inside a file named test_*.py or *_test.py, so pytest can discover it.

**2. What does AAA stand for?**

Arrange, Act, Assert: set up the data, call the code, check the result.

**3. How do you test that a function raises an exception?**

Call it inside 'with pytest.raises(ValueError):'. The test fails if that exception is not raised.

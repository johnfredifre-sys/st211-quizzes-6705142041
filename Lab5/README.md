# Lab 5: Parameterized Testing

**Course:** 192-211 Automated Software Testing
**Student:** Zaw Ye Yint Htoo  
**Student ID:** 6705142041
**University:** Siam University

This lab covers `parametrize`, cross-product, custom IDs, parametrized fixtures, JSON/CSV data.

## Key Takeaway
One test function can cover many cases, each reported separately.

## Overview
- [`basic-parameterization/`](basic-parameterization/): One test, many inputs
- [`multiple-parameters/`](multiple-parameters/): Cross-product and tuple cases
- [`ids-and-xfail/`](ids-and-xfail/): Readable case names and known failures
- [`parametrized-fixtures/`](parametrized-fixtures/): Repeating tests through a fixture
- [`external-data/`](external-data/): Cases loaded from JSON and CSV

## Directory Structure
```
Lab05-Parameterized-Testing/
├── basic-parameterization/
├── multiple-parameters/
├── ids-and-xfail/
├── parametrized-fixtures/
├── external-data/
```

## Run
Run from inside a subfolder:
```
cd basic-parameterization
python -m pytest -v
```

## Review Questions

**1. Stacking 3 values and 4 values runs how many tests?**

12, because every value is paired with every other.

**2. Why add custom IDs?**

A failure then names the scenario, so you can tell what broke at once.

**3. parametrize vs fixture(params=...)?**

parametrize affects the one test it decorates. A parametrized fixture repeats every test that uses it.

**4. How does data-driven testing help a non-programmer?**

They can add cases by editing a CSV or JSON file without writing Python.

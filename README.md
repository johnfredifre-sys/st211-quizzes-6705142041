# 192-211 Automated Software Testing

My lab work for the course at Siam University, written in Python with `pytest`. Each lab has its own folder, split by topic, with run instructions and review answers.

## Student Information

| Item | Information |
|---|---|
| Name | Zaw Ye Yint Htoo |
| Student ID | 6705142041 |
| Course | Automated Software Testing (192-211) |

## Labs

| Lab | Title | Topics | Guide |
|---|---|---|---|
| 01 | [Testing Fundamentals](Lab01-Testing-Fundamentals/) | pytest discovery, plain `assert`, reading output, `pytest.raises` | [README](Lab01-Testing-Fundamentals/README.md) |
| 02 | [Effective Test Cases](Lab02-Effective-Test-Cases/) | AAA pattern, test independence, boundary values, descriptive names, positive and negative cases | [README](Lab02-Effective-Test-Cases/README.md) |
| 03 | [Assertions and Organization](Lab03-Assertions-Organization/) | collection and float assertions, test classes, markers, skip/xfail, `pytest.ini` | [README](Lab03-Assertions-Organization/README.md) |
| 04 | [Fixtures and Test Data](Lab04-Fixtures-Test-Data/) | fixtures, `yield` teardown, scope, `conftest.py`, factory fixtures | [README](Lab04-Fixtures-Test-Data/README.md) |
| 05 | [Parameterized Testing](Lab05-Parameterized-Testing/) | `parametrize`, cross-product, custom IDs, parametrized fixtures, JSON/CSV data | [README](Lab05-Parameterized-Testing/README.md) |
| 06 | [Mocking and Test Doubles](Lab06-Mocking-Test-Doubles/) | `Mock`, `patch`, `patch.object`, call verification, `side_effect` | [README](Lab06-Mocking-Test-Doubles/README.md) |
| 07 | [Code Coverage](Lab07-Code-Coverage/) | line and branch coverage, finding missed lines, `.coveragerc`, minimum threshold | [README](Lab07-Code-Coverage/README.md) |

## Assignment

| Folder | Topics | Guide |
|---|---|---|
| [RomanConversion](RomanConversion/) | two-way conversion, input validation, parameterized and round-trip tests | [README](RomanConversion/README.md) |

## What Is Inside Each Lab

### Lab 01: Testing Fundamentals
[`failures-and-exceptions`](Lab01-Testing-Fundamentals/failures-and-exceptions/), [`first-test`](Lab01-Testing-Fundamentals/first-test/), [`real-function`](Lab01-Testing-Fundamentals/real-function/), [`test-results`](Lab01-Testing-Fundamentals/test-results/)

**Takeaway:** A test arranges data, acts once, then checks the result.

### Lab 02: Effective Test Cases
[`aaa-pattern`](Lab02-Effective-Test-Cases/aaa-pattern/), [`boundary-values`](Lab02-Effective-Test-Cases/boundary-values/), [`descriptive-names`](Lab02-Effective-Test-Cases/descriptive-names/), [`positive-negative`](Lab02-Effective-Test-Cases/positive-negative/), [`test-independence`](Lab02-Effective-Test-Cases/test-independence/)

**Takeaway:** Bugs tend to hide at the edges of a range, and each test should stand alone.

### Lab 03: Assertions and Organization
[`assertion-types`](Lab03-Assertions-Organization/assertion-types/), [`custom-markers`](Lab03-Assertions-Organization/custom-markers/), [`pytest-ini`](Lab03-Assertions-Organization/pytest-ini/), [`skip-and-xfail`](Lab03-Assertions-Organization/skip-and-xfail/), [`test-classes`](Lab03-Assertions-Organization/test-classes/)

**Takeaway:** Markers and shared config let one suite be run in different ways.

### Lab 04: Fixtures and Test Data
[`conftest-sharing`](Lab04-Fixtures-Test-Data/conftest-sharing/), [`factory-fixtures`](Lab04-Fixtures-Test-Data/factory-fixtures/), [`first-fixture`](Lab04-Fixtures-Test-Data/first-fixture/), [`fixture-scope`](Lab04-Fixtures-Test-Data/fixture-scope/), [`setup-teardown`](Lab04-Fixtures-Test-Data/setup-teardown/)

**Takeaway:** Fixtures keep setup in one place while each test still gets clean data.

### Lab 05: Parameterized Testing
[`basic-parameterization`](Lab05-Parameterized-Testing/basic-parameterization/), [`external-data`](Lab05-Parameterized-Testing/external-data/), [`ids-and-xfail`](Lab05-Parameterized-Testing/ids-and-xfail/), [`multiple-parameters`](Lab05-Parameterized-Testing/multiple-parameters/), [`parametrized-fixtures`](Lab05-Parameterized-Testing/parametrized-fixtures/)

**Takeaway:** One test function can cover many cases, each reported separately.

### Lab 06: Mocking and Test Doubles
[`mock-objects`](Lab06-Mocking-Test-Doubles/mock-objects/), [`patching`](Lab06-Mocking-Test-Doubles/patching/), [`side-effects`](Lab06-Mocking-Test-Doubles/side-effects/), [`verifying-calls`](Lab06-Mocking-Test-Doubles/verifying-calls/), [`why-mock`](Lab06-Mocking-Test-Doubles/why-mock/)

**Takeaway:** Patch a name where it is used, so tests never touch the real dependency.

### Lab 07: Code Coverage
[`branch-coverage`](Lab07-Code-Coverage/branch-coverage/), [`coverage-config`](Lab07-Code-Coverage/coverage-config/), [`fill-the-gaps`](Lab07-Code-Coverage/fill-the-gaps/), [`run-coverage`](Lab07-Code-Coverage/run-coverage/)

**Takeaway:** Coverage shows what ran, not whether the result was checked.

## Setup

```bash
python -m venv venv
venv\Scripts\activate          # Windows (macOS/Linux: source venv/bin/activate)
python -m pip install pytest pytest-cov
```

## Running Tests

Run from inside a topic folder, because several folders reuse module names such as `bank.py`.

```bash
cd Lab01-Testing-Fundamentals/real-function
python -m pytest -v
```

| Option | Meaning |
|---|---|
| `-v` | list each test by name |
| `-s` | show `print()` output |
| `-m smoke` | run only tests with a marker |
| `--cov=. --cov-branch` | measure branch coverage |

## Expected Results That Are Not Plain Passes

| Folder | Result | Reason |
|---|---|---|
| `Lab03-.../skip-and-xfail` | skipped, xfail, xpass | shows each outcome |
| `Lab05-.../ids-and-xfail` | xfail | a deliberately wrong expected value |
| `Lab02-.../test-independence` | `test_b_withdraw` fails if run alone | shows the problem with shared state |

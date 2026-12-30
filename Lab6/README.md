# Lab 6: Mocking and Test Doubles

**Course:** 192-211 Automated Software Testing
**Student:** Zaw Ye Yint Htoo  
**Student ID:** 6705142041
**University:** Siam University

This lab covers `Mock`, `patch`, `patch.object`, call verification, `side_effect`.

## Key Takeaway
Patch a name where it is used, so tests never touch the real dependency.

## Overview
- [`why-mock/`](why-mock/): Controlling an unpredictable dependency
- [`mock-objects/`](mock-objects/): Injecting a mock gateway
- [`patching/`](patching/): patch as context, decorator and patch.object
- [`verifying-calls/`](verifying-calls/): Checking how a dependency was called
- [`side-effects/`](side-effects/): Failures, retries and fixed time

## Directory Structure
```
Lab06-Mocking-Test-Doubles/
├── why-mock/
├── mock-objects/
├── patching/
├── verifying-calls/
├── side-effects/
```

## Run
Run from inside a subfolder:
```
cd why-mock
python -m pytest -v
```

## Review Questions

**1. Why mock a payment gateway? Two reasons.**

A real call could charge real money, and it depends on the network, which makes tests slow and unreliable.

**2. return_value vs side_effect?**

return_value gives the same value every call. side_effect can raise an exception, return items in sequence or run a function.

**3. app does 'import requests' and calls requests.get. What do you patch?**

app.requests.get

**4. Why can a mistyped assertion pass, and how to prevent it?**

Mock creates any attribute on demand, so the typo does nothing. Use Mock(spec=...) or patch(..., autospec=True).

**5. Name one thing not to mock, and why.**

A simple pure function: it is already fast and predictable, so mocking it only ties the test to the implementation.

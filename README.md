# SDET Automation Portfolio

![API Tests](https://github.com/jc-frias/sdet-automation-portfolio/actions/workflows/api-tests.yml/badge.svg)

Test automation framework built in **Python** covering **Android mobile UI** (Appium) and **REST APIs** (requests), with continuous integration on GitHub Actions.

It reflects my move from manual QA to SDET after 5+ years in quality engineering, most recently testing Android and iOS apps and point-of-sale hardware integrations on a payments platform.

## Highlights

- **Page Object Model** with a shared `BasePage` of reusable, wait-based actions
- **Explicit waits** instead of sleeps, used to fix flaky tests and stale element issues
- **Data-driven tests** with `pytest.mark.parametrize`
- **API tests with fixtures** that create their own test data and clean it up afterwards
- **Known bugs documented as `xfail` (strict)**, so the suite alerts when a bug gets fixed
- **Evidence on failure**: screenshot embedded in the HTML report, plus the device logcat captured only for that test
- **CI pipeline** running the API suite on every push

## Tech stack

| Area | Tools |
|---|---|
| Language | Python 3.13 |
| Mobile UI | Appium 3.6 (UiAutomator2), Android emulator (Android 16) |
| API | requests |
| Test runner | pytest, pytest-html |
| CI | GitHub Actions |

## Project structure

```
api_tests/            REST API tests (JSONPlaceholder, Restful-Booker)
mobile_tests/         Android UI tests for the Sauce Labs My Demo App
  ├── pages/          Page Objects (one per screen) and the shared BasePage
  ├── tests/          Test modules
  ├── conftest.py     Driver fixture and evidence-on-failure hook (screenshot + logcat)
  └── pytest.ini      Import path and test discovery settings
calculator_tests/     First Appium exercise (Android Calculator)
.github/workflows/    CI pipeline
```

## Test coverage

### Mobile UI (Sauce Labs My Demo App)

| Area | What is covered |
|---|---|
| Catalog | Open products and verify details, scroll to the end of the list, find a product by name |
| Login | Valid users, locked user, required-field validation, invalid credentials |
| Cart | Empty cart message |
| Reviews | Star rating pop-up for each product and rating (1 to 5) |
| **Purchase (end to end)** | Login → product → cart → shipping → payment → place order → order confirmation |

### API

| API | What is covered |
|---|---|
| JSONPlaceholder | GET and POST, status codes, boundary values, negative cases |
| Restful-Booker | Token authentication, full CRUD (create, read, update, delete), chained tests, unauthorized update, automatic cleanup |

## Bugs found

While automating, the suite surfaced real defects in the demo apps. They are kept in the suite as `xfail` so they stay visible:

| Bug | Severity |
|---|---|
| Login accepts invalid credentials (any non-empty user and password) | High, security |
| App crashes when opening several catalog products (e.g. 2nd item and items below the first screen) | High |
| Booking API silently changes an invalid date (Nov 31) to Dec 1 instead of rejecting it | Medium |
| Booking API returns 200 / 201 / 403 / 405 where REST conventions expect 201 / 200-204 / 401 / 404 | Low |

## Design decisions

- **Pages perform actions, tests make assertions.** Page objects return values (`True`/`False`, text); only tests decide pass or fail.
- **Tests create their own data.** API tests use fixtures instead of relying on shared IDs, which made a flaky CI test deterministic.
- **Fail close to the cause.** The login flow waits for the screen transition, so a failed login is reported at login, not several steps later.
- **CI runs the API suite only.** GitHub-hosted runners have no Android emulator; mobile tests run locally. Next step would be an emulator in CI or a cloud device farm.

## How to run

```bash
pip install -r requirements.txt
```

**API tests** (no extra setup):

```bash
pytest api_tests -v
```

**Mobile tests** (requires the Appium server, the UiAutomator2 driver and an Android emulator with the My Demo App installed):

```bash
appium
cd mobile_tests
pytest -v --html=report.html
```

## Next steps

- Verify product, price and total on the order review screen
- Run mobile tests in CI
- Web UI tests with Playwright

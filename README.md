# Campus Assistance | Manual QA & Selenium

[Live demo](https://campusassistance.vercel.app/) · [Application source](https://github.com/ViveksScripts/HelpDesk) · [Vivek Yadav](https://github.com/ViveksScripts) · [GitHub Actions](https://github.com/ViveksScripts/Campus-Assistance-Manual-QA-Testing/actions)

CSJMU Sahayak helps students find services, ask questions and track support requests. This QA review follows a student from the first search through ticket creation and checks whether the assistant gives advice consistent with the service catalogue.

## Results at a glance

| Run | Environment | Executed | Passed | Failed | Evidence |
| --- | --- | ---: | ---: | ---: | --- |
| Manual · 18 Dec 2026 | Windows, Chrome and ChatGPT in-app browser | 29 | 28 | 1 | [Execution notes](Evidence.md) |
| Selenium · [Run 3](https://github.com/ViveksScripts/Campus-Assistance-Manual-QA-Testing/actions/runs/50294649870) | Ubuntu, headless Chrome, Python 3.12 | 7 | 6 | 1 | [Execution log](https://github.com/ViveksScripts/Campus-Assistance-Manual-QA-Testing/blob/main/Evidence/run.txt) |

Both runs identified **one shared defect**. The automated tests repeat selected manual scenarios, so the counts overlap.

## BUG-01 · Lost ID card instructions

**Open** · Medium severity · P2 suggested priority · [Bug report workbook](Campus-Assistance-Bug-Reports.xlsx)

Ask the [assistant](https://campusassistance.vercel.app/assistant) “I lost my ID card. How do I get a duplicate?” Then follow **View ID Card details**. The reply repeats the question as a suggestion and skips a document a student may need before visiting the desk.

| TC-25 · Assistant answer | TC-26 · Service requirements |
| --- | --- |
| ![Generic issue instructions in chat](Evidence/TC-25-assistant.png) | ![Lost-card complaint requirement on the service page](Evidence/TC-26-documents.png) |
| Lists the standard card issue steps. | Lists an FIR or written complaint copy for a lost card. |

**Workaround** — Open [ID Card details](https://campusassistance.vercel.app/services/id-card) and review Required documents. The comparison uses the demo's own guidance. It does not establish official university policy.

**Retest** — Check both the suggested question and a fresh chat. Confirm the answer mentions the lost-card document and does not suggest the same question again. Selenium checks for FIR or complaint in the chat page text. The repeated suggestion needs manual review.

## Manual QA

[Download test cases](Campus-Assistance-Test-Cases.xlsx) · [Read observations](Evidence.md) · [Browse all ten screenshots](Evidence/)

| Case IDs | Coverage | Passed / executed |
| --- | --- | ---: |
| TC-01–10 | Home, compact navigation, service count, search and recovery | 10 / 10 |
| TC-11–14, TC-24–26 | Assistant, fallback, ID Card details and consistency | 6 / 7 |
| TC-15–18, TC-27–28 | Required fields, optional enrollment, category handoff and submission | 6 / 6 |
| TC-19–21, TC-23 | Missing ID, lowercase lookup and reload persistence | 4 / 4 |
| TC-22, TC-29 | Blank admin login and roadmap preview labels | 2 / 2 |

The manual Admission request **CSJMU-2048** remained Pending after reload. Each automated run creates its own synthetic request and reads the generated ID. Screenshots can therefore show a different number.

## Selenium automation

[Python suite](Selenium-Automation/suite.py) · [Workflow](.github/workflows/campus.yml) · [Latest log](Evidence/run.txt)

Each page script runs independently. [suite.py](Selenium-Automation/suite.py) shares the Chrome setup and discovers all five scripts. Each test gets a fresh browser session.

| Page script | Checks | Evidence |
| --- | --- | --- |
| [test_services.py](Selenium-Automation/test_services.py) | Mixed case, no matches and clearing the filter | [Hostel](Evidence/TC-06-hostel.png) · [Empty](Evidence/TC-08-empty.png) |
| [test_request.py](Selenium-Automation/test_request.py) | Required fields, preselected ID Card and whitespace rejection | [Blank](Evidence/TC-15-required.png) · [Whitespace](Evidence/TC-28-whitespace.png) |
| [test_tracking.py](Selenium-Automation/test_tracking.py) | Create a ticket, reload, search an unknown ID and recover using lowercase | [Submitted](Evidence/TC-17-created.png) · [Tracked](Evidence/TC-21-tracked.png) |
| [test_admin.py](Selenium-Automation/test_admin.py) | Reject a blank login | [Validation](Evidence/TC-22-login.png) |
| [test_assistant.py](Selenium-Automation/test_assistant.py) | Unknown question to support form and lost-card guidance | [Fallback](Evidence/TC-14-fallback.png) · [Reply](Evidence/TC-25-assistant.png) · [Requirements](Evidence/TC-26-documents.png) |

### Run locally

Use Python 3.12, Google Chrome and an internet connection. From the repository root, run these commands in a virtual environment.

~~~bash
python -m pip install selenium==4.29.0
python Selenium-Automation/suite.py
~~~

To run only the service page, use `python Selenium-Automation/test_services.py`. Substitute any script listed above for another page.

Each test opens a fresh Chrome session. The suite writes PNG files to Evidence and prints results to the terminal. A failed assertion returns a nonzero exit code. Run 3 is red because the lost-card assertion failed.

### Run on GitHub

Open **Actions → Campus browser checks → Run workflow** on main. Changes to the suite or workflow also trigger a run. The workflow saves screenshots and run.txt even when a test fails. For a specific historical result, use that run's evidence commit.

### Scope limits

All requests used synthetic data. Admin coverage ends at blank login rejection. Authenticated updates, physical mobile devices and load testing were outside this review. The roadmap check covers preview labels only.

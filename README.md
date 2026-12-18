# Campus Assistance · Manual QA Testing

[Live application](https://campusassistance.vercel.app/) · [HelpDesk source code](https://github.com/ViveksScripts/HelpDesk) · [Vivek Yadav](https://github.com/ViveksScripts)

Campus Assistance, also called **CSJMU Sahayak**, helps students find university services, ask questions and track support requests. This repository documents a manual test run on the deployed student demo.

## Test execution summary

**18 December 2026** · Windows · Google Chrome and the ChatGPT in-app browser

| Area | Cases | Passed | Failed |
| --- | --- | ---: | ---: |
| Home, navigation and service search | TC-01–10 | 10 | 0 |
| Assistant and ID Card details | TC-11–14, TC-24–26 | 6 | 1 |
| Request form and confirmation | TC-15–18, TC-27–28 | 6 | 0 |
| Ticket tracking | TC-19–21, TC-23 | 4 | 0 |
| Admin sign-in and roadmap labels | TC-22, TC-29 | 2 | 0 |
| **Total** | **29 executed** | **28** | **1** |

The admission request reached **Pending** and remained visible after a reload. The one failure involved lost-card guidance. The assistant left out a document listed on the service page.

## QA documentation

| File | What it contains |
| --- | --- |
| [Manual test cases · Excel](Campus-Assistance-Test-Cases.xlsx) | Steps, inputs, expected and actual results, browser, status and linked defect ID for every check |
| [Bug reports · Excel](Campus-Assistance-Bug-Reports.xlsx) | Reproduction steps, impact rating, suggested priority and status |
| [Execution evidence · Markdown](Evidence.md) | Observed messages, synthetic ticket history and the two attempts that reproduced BUG-01 |

## Open defect · BUG-01

**Lost-card FAQ repeats the question and omits a required document**  
Medium severity · P2 suggested priority · [Read the comparison](Evidence.md)

Ask the [assistant](https://campusassistance.vercel.app/assistant) “I lost my ID card. How do I get a duplicate?” The reply describes the standard issue process and offers the same question again. The [ID Card page](https://campusassistance.vercel.app/services/id-card) lists an FIR or written complaint copy for a lost card. Students can open **View ID Card details** to see the requirement.

## Repeat the ticket check

1. Open [Raise a Request](https://campusassistance.vercel.app/new-request). Use **Demo Student**, leave enrollment blank and select **Admission**.
2. Enter “Please confirm which documents are required for admission.” Submit once and save the generated ID.
3. Open [Track](https://campusassistance.vercel.app/track) in the same browser session. Search for the ID in lowercase.
4. Compare the category, description and status with the submitted request. Reload and check the list again.

## Scope and limits

The run covered visible behavior, including invalid inputs and recovery. A negative test passed when the application rejected invalid input as expected. The compact menu was checked in a narrow desktop window. The roadmap check covered preview labels only.

Admin coverage ends at rejection of a blank login. Authenticated status updates, physical mobile devices, load testing and university policy verification were outside this run. The application and its source code were unchanged.

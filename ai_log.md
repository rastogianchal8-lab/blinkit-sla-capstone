# AI Log

## 1. Prompt used
**Task:** Help me write the wording of my requirements document, dashboard spec and one-page report for the Blinkit delivery project.
**Context:** The project is about Blinkit deliveries. The KPI is Sub-10-Minute Compliance, with a target of 80%. I gave my own numbers from my SQL queries and spreadsheet.
**Constraints:** Use only the numbers I give. Do not calculate anything. Do not add images, PDFs or links.
**Format:** Markdown with short sections, written in plain words.

## 2. Problems in the first draft and how I fixed them
| # | Problem in first draft | Prompt fix |
|---|---|---|
| 1 | The W3 section had a placeholder instead of the 4th and 5th cell values. | I told the AI to write every value and leave no placeholders. I took the real values from my own SQL output (Powai - Evening 74.26 and Powai - Lunch 77.87). |
| 2 | The W5 section did not say what colour to use, so the colours were not consistent. | I asked for a colour rule on every worksheet: red for a problem, grey for everything else. |

## 3. Validation note
- **Title:** Blinkit Delivery SLA Diagnostic
- **Sources:** The project brief, the database blinkit_sla.db, my SQL files, the five exported CSV files and my spreadsheet blinkit_capstone.xlsx.
- **How AI was used:** AI helped me write the wording of the documents. It did not calculate any numbers. All numbers come from my own SQL queries and spreadsheet.
- **Manual checks:** I compared my results with the checkpoints in the brief, for example 79.01% overall. I also counted the words in the one-page report (185, under the 350 limit).
- **What I changed:** I rewrote the story and recommendations in my own words, added numbers to the recommendations, fixed the missing values, and moved my documents into the docs folder.
- **Limits of the analysis:** The data shows where deliveries are slow, but not why. Only delivered orders are counted. It covers one data period.
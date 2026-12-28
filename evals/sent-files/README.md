# Questions about a file

Does The Machine read the right number from a file someone sends it in Slack or Telegram? `run.py` puts made-up files through the real
readers (`machine/app/sent_files.py`) and the real tool loop (`machine/owner_tools.py`): a scanned invoice, a drawn whiteboard (in a printed letter, no real handwriting), a workbook with
two sheets, its PDF with empty cells, a contract of 31,000 characters, a screenshot of an error and a CSV of 3,000 orders. Three questions
each, the last one also as a next message, without the file.

2026-12-28, GPT-6.2 Sol at low thinking, pictures by GPT-6 Luna, graded by GPT-6.1 Terra:

| | Right | Wrong | Can't tell |
| --- | --- | --- | --- |
| Before (without the PDF table) | 15 | 1 | 8 |
| The PDF table, before | 1 | 3 | 0 |
| After, each question's last run | 28 | 0 | 0 |

What was wrong: a number after an empty cell in a PDF table was read as the empty column's, scans gave no words, and only the first 24,000
characters were there, so a late clause, order or total was missing. The model still says so when a file is not read whole.

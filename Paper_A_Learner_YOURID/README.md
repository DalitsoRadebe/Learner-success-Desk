Learner Success Desk

Offline desktop application for learner registration, quiz outcomes, follow-up dates, record management, and a short number-guessing game.

System flow

Input > validation > calculations > storage > GUI

1- Input: the user enters learner details through menu prompts or imports records from "learners.csv"; the number game also receives guesses.

2- Validation: required fields, learner type, quiz mark (whole number, 0–100), and registration date (valid YYYY-MM-DD) are checked.
3- Calculations: each valid learner is classified as "PASS" or "AT RISK", assigned a fee, and given a follow-up date 14 days after registration.
4- Storage: valid records are inserted or updated in the SQLite "learners" table; duplicate or invalid records are rejected.
5- GUI/game output: the console menu/list/report or number-game messages show the result, with "report.txt" receiving the generated report.

INPUT learner data
VALIDATE required fields AND type
IF invalid:
    display an error AND reject to record
ELSE:

  STORE record in SQLite
 DISPLAY confirmation, learner details/report


 Foreseeable errors

 Invalid quiz mark or registration date: text such as "abc", a mark outside 0–100, or an invalid date can fail validation. The system should display a specific rejection message instead of storing the record.
Duplicate learner ID : importing or registering an existing learner-id can cause a duplicate-key rejection, The application should report th problem clearly and still be usable.
CSV or database failure: a missing CSV file or inaccessible SQLite database can prevent data import or storage. The system should display a file/database error and avoid corrupting existing records.



Requirements

 No API or internet access required

Run

Open this "Paper_A_Learner_YOURID" folder in VS Code and run:

app.py

Files

app.py - application entry point and menu
logic.py -  validation and business rules
database.py - SQLite database operations
offline_api.py - source-only future REST integration placeholder
learners.csv - original starter CSV
learner.db - SQLite database
report.txt - generated summary report

 Business Rules

Quiz marks must be whole numbers from 0 to 100.
 Learner types are "Standard" or "Funded".
Marks of 60 or above are "PASS"; lower marks are "AT RISK".
Standard fee: R500.00. Funded fee: R250.00.
 Follow-up date is registration date plus 14 calendar days.




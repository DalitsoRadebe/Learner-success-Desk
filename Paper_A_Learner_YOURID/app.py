import argparse
import csv
import random
import tkinter as tk
from tkinter import ttk
from pathlib import Path

import database
from logic import Learner, money, validate_learner


BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "learners.csv"
REPORT_PATH = BASE_DIR / "report.txt"



def prompt_learner():
    return {
        "learner_id": input("Learner ID: "),
        "name": input("Name: "),
        "programme": input("Programme: "),
        "quiz_mark": input("Quiz mark (0-100): ").strip(),
        "learner_type": input("Learner type (Standard/Funded): "),
        "registered_on": input("Registration date (YYYY-MM-DD): "),
    }


def import_csv(path: Path = CSV_PATH, reset: bool = False):
    if not path.exists():
        print(f"CSV file not found: {path}")
        return
    if reset:
        database.clear_database()

        accepted = []
    
    rejected = []
    



    
    with path.open("r", newline="", encoding="utf-8-sig") as source:
        for row in csv.DictReader(source):
            learner, error = validate_learner(row)
            
            if learner:
                
                if database.insert_learner(learner):
                    accepted.append(learner)
                
                else:
                    rejected.append((row, "duplicate learner_id"))
            else:
                rejected.append((row, error))
    
    
    print(f"Accepted: {len(accepted)}, Rejected: {len(rejected)}")
    
    
 
    
    generate_report(accepted, rejected)


def list_learners():
    
    rows = database.list_learners()
    if not rows:
        print("No learner records.")
        return
    print("\nID | Name | Programme | Mark | Result | Type | Fee | Follow-up")
    
    
    for row in rows:
        
        result = "PASS" if row["quiz_mark"] >= 60 else "AT RISK"
        
        fee = 500 if row["learner_type"] == "Standard" else 250
        
        print(f"{row["learner_id"]} | {row["name"]} | {row["programme"]} | {row["quiz_mark"]} | {result} | {row["learner_type"]} | {money(fee)} | {row["follow_up_date"]}")
              
              


def register_learner():
    
    
    learner, error = validate_learner(prompt_learner())
    
    if error:
        print("REJECTED:", error)
        return
    
    
    if database.insert_learner(learner):
        
        
        print("Learner Successfully registered.")

        print("Follow-up date:", learner.follow_up_date)
    else:
        
        print("REJECTED: learner_id already exists")


def update_or_delete_learner():

    learner_id = input("Learner ID: ")
    
    is_leanerAvailable = database.find_learner(learner_id)
    if not is_leanerAvailable:
    
        print("Learner not found.")
    
        return
    
    choice = input("Update (U) or Delete (D)? ")
    
    if choice == "D":
    
        print("Deleted.") if database.delete_learner(learner_id) else print("Could not delete.")
    
    
    elif choice == "U":
     
        learner, error = validate_learner(prompt_learner() | {"learner_id": learner_id})
        
        
        if error:
            
            print("REJECTED:", error)
        
        elif database.update_learner(learner):
            
            print("Learner updated.")
        
        else:
            print("Could not update learner.")


def generate_report(accepted=None, rejected=None):
    summary = database.get_summary()
    lines = [
        "Learner Success Desk Report",
        "- - - - - - - - - - - - - - ",
       
        f"Accepted records: {summary["accepted"]}",
        f"PASS: {summary["pass"]}",
        f"AT RISK: {summary["at_risk"]}",
        "Distinct programmes: " + (", ".join(summary["programmes"]) if summary["programmes"] else "None"),
        f"Total fees: {money(summary['total_fees'])}",
        "",
        "Accepted learner records:",
    ]



    for row in database.list_learners():
        
        result = "PASS" if row["quiz_mark"] >= 60 else "AT RISK"
        
        
        lines.append(
            
            f"{row["learner_id"]} | {row["name"]} | {row["programme"]} | {row["quiz_mark"]} | {result} | {row["learner_type"]} | Follow-up: {row["follow_up_date"]}"

        )


    lines += ["", "Rejected records:"]

    if rejected:
    
        for row, reason in rejected:
            lines.append(f"{row.get('learner_id', 'UNKNOWN')} | {reason}")
    
    else:
        
        lines.append("None")
    
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    
    print("\n".join(lines))


def number_game():


    secret = random.randint(1, 5)
    print("Number challenge: guess a number from 1 to 5.")
    for attempt in range(1, 4):
        try:
            
            guess = int(input(f"Attempt {attempt}/3: ").strip())
        
        except ValueError:
            print("Enter a whole number.")
            
            continue
        
        if guess == secret:
            print("Correct!")
            
            return
        
        print("Too low." if guess < secret else "Too high.")
    
    
    print("Challenge ended. The number was", secret)


class LearnerDeskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Learner Success Desk")
        self.root.geometry("980x640")
        self.root.minsize(800, 560)

        database.initialize_database()

        
        self.learner_id = tk.StringVar()
        self.name = tk.StringVar()
        self.programme = tk.StringVar()
        self.quiz_mark = tk.StringVar()
        self.learner_type = tk.StringVar()
        self.registered_on = tk.StringVar()

        
        form = ttk.LabelFrame(root, text="Learner Details", padding=12)
        form.pack(fill="x", padx=12, pady=(12, 6))

        labels = (
            ("Learner ID", "learner_id"),
            ("Learner name", "name"),
            ("Programme", "programme"),
            ("Quiz mark (0-100)", "quiz_mark"),
            ("Learner type", "learner_type"),
            ("Registration date (YYYY-MM-DD)", "registered_on"),
        )

        self.entries = {}

        for row, (label_text, field) in enumerate(labels):
            ttk.Label(form, text=label_text).grid(
                row=row,
                column=0,
                sticky="w",
                padx=5,
                pady=5
            )

            entry = ttk.Entry(form, width=40)

            if field == "learner_id":
                entry.config(textvariable=self.learner_id)
            elif field == "name":
                entry.config(textvariable=self.name)
            elif field == "programme":
                entry.config(textvariable=self.programme)
            elif field == "quiz_mark":
                entry.config(textvariable=self.quiz_mark)
            elif field == "learner_type":
                entry.config(textvariable=self.learner_type)
            elif field == "registered_on":
                entry.config(textvariable=self.registered_on)

            entry.grid(row=row, column=1, sticky="ew", padx=5, pady=5)
            self.entries[field] = entry

        self.create_buttons()

    def create_buttons(self):

        
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill="x", padx=10, pady=10)

        ttk.Button(
            button_frame,
            text="Save Learner",
            command=self.save_learner
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="Clear Form",
            command=self.clear_form
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="Load Learners",
            command=self.load_learners
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="Generate Report",
            command=self.generate_report
        ).pack(side="left", padx=5)

        
        list_frame = ttk.LabelFrame(self.root, text="Saved Learners")
        list_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.learner_listbox = tk.Listbox(
            list_frame,
            height=10,
            width=100
        )

        self.learner_listbox.pack(fill="both", expand=True, padx=5, pady=5)

        
        self.status_label = ttk.Label(
            self.root,
            text="Ready",
            foreground="blue"
        )

        self.status_label.pack(fill="x", padx=10, pady=5)

    def save_learner(self):
        learner_data = {
            "learner_id": self.learner_id.get().strip(),
            "name": self.name.get().strip(),
            "programme": self.programme.get().strip(),
            "quiz_mark": self.quiz_mark.get().strip(),
            "learner_type": self.learner_type.get().strip(),
            "registered_on": self.registered_on.get().strip(),
        }
        learner, error = validate_learner(learner_data)

        if error:
            self.status_label.config(text="REJECTED: " + error)
            return

        if database.insert_learner(learner):
            self.status_label.config(text="Learner saved successfully.")
            self.load_learners()
        else:
            self.status_label.config(text="REJECTED: learner_id already exists")

    def load_learners(self):
        self.learner_listbox.delete(0, tk.END)
        for row in database.list_learners():
            result = "PASS" if row["quiz_mark"] >= 60 else "AT RISK"
            self.learner_listbox.insert(
                tk.END,
                f'{row["learner_id"]} | {row["name"]} | {row["programme"]} | '
                f'{row["quiz_mark"]} | {result} | {row["learner_type"]} | Follow-up: {row["follow_up_date"]}'
            )
        self.status_label.config(text="Learners loaded.")

    def generate_report(self):
        generate_report()
        self.status_label.config(text="Report generated.")

    def clear_form(self):
        self.learner_id.set("")
        self.name.set("")
        self.programme.set("")
        self.quiz_mark.set("")
        self.learner_type.set("")
        self.registered_on.set("")
        self.status_label.config(text="Form cleared.")


def menu():
    while True:
        print("\nLearner Success Desk")
        print("1. Register learner")
        print("2. Import starter CSV")
        print("3. List learners")
        print("4. Update/Delete learner")
        print("5. Show report")
        print("6. Number-guess challenge")
        print("7. Exit")
        choice = input("Choose: ")
        if choice == "1": register_learner()
        elif choice == "2": import_csv(reset=True)
        elif choice == "3": list_learners()
        elif choice == "4": update_or_delete_learner()
        elif choice == "5": generate_report()
        elif choice == "6": number_game()
        elif choice == "7": print("Thank you for using the Learner Success Desk"); break
        else: print("Invalid choice.")

def main():

    parser = argparse.ArgumentParser(description="Learner Success Desk")

    parser.add_argument("--demo", action="store_true", help="import starter data and print the report")

    args = parser.parse_args()

    database.initialize_database()
    if args.demo:
        import_csv(reset=True)
    else:
        menu()


if __name__ == "__main__":
    main()


import tkinter as tk

if __name__ == "__main__":
    root = tk.Tk()
    app = LearnerDeskApp(root)
    root.mainloop()
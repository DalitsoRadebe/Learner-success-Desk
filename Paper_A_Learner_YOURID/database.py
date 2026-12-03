import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).with_name("learner.db")


def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with connect() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS learners (
                learner_id TEXT PRIMARY KEY,
               
                 name TEXT NOT NULL,
                programme TEXT NOT NULL,
                quiz_mark INTEGER NOT NULL,
                learner_type TEXT NOT NULL,
                registered_on TEXT NOT NULL,
                follow_up_date TEXT NOT NULL
            )
        """)


def clear_database():
    with connect() as connection:
     
        connection.execute("DELETE FROM learners")


def insert_learner(learner) -> bool:
    with connect() as connection:
        try:
            
            connection.execute("""
                INSERT INTO learners
            
                (learner_id, name, programme, quiz_mark, learner_type, registered_on, follow_up_date)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                learner.learner_id, learner.name, learner.programme, learner.quiz_mark,
                learner.learner_type, learner.registered_on, learner.follow_up_date,
            ))
            return True
        
        except sqlite3.IntegrityError:
            return False


def update_learner(learner) -> bool:
    with connect() as connection:
        cursor = connection.execute("""
            UPDATE learners SET name=?, programme=?, quiz_mark=?, learner_type=?,
            registered_on=?, follow_up_date=? WHERE learner_id=?
        """, (
            learner.name, learner.programme, learner.quiz_mark, learner.learner_type,
            learner.registered_on, learner.follow_up_date, learner.learner_id,
        ))
        return cursor.rowcount == 1


def delete_learner(learner_id: str) -> bool:
    with connect() as connection:
        cursor = connection.execute("DELETE FROM learners WHERE learner_id=?", (learner_id,))
        return cursor.rowcount == 1


def find_learner(learner_id: str):
    
    with connect() as connection:
        return connection.execute(
            "SELECT * FROM learners WHERE learner_id=?", (learner_id,)
        ).fetchone()


def list_learners():
    with connect() as connection:
        return connection.execute("SELECT * FROM learners ORDER BY learner_id").fetchall()


def get_summary():
    with connect() as connection:
        rows = connection.execute("SELECT * FROM learners").fetchall()
        
        pass_count = sum(row["quiz_mark"] >= 60 for row in rows)
        
        at_risk_count = sum(row["quiz_mark"] < 60 for row in rows)
        programmes = sorted({row["programme"] for row in rows})
        total_fees = sum(500 if row["learner_type"] == "Standard" else 250 for row in rows)
        return {
            "accepted": len(rows),
            "pass": pass_count,
            "at_risk": at_risk_count,
            "programmes": programmes,
            "total_fees": total_fees,
        }



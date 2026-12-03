

from dataclasses import dataclass
from datetime import date, datetime, timedelta


@dataclass(frozen=True)
class Learner:
    learner_id: str
    name: str
    programme: str
    quiz_mark: int
    learner_type: str
    registered_on: str

    @property
    def result(self) -> str:
        return "PASS" if self.quiz_mark >= 60 else "AT RISK"

    @property
    def fee(self) -> int:
        return 500 if self.learner_type == "Standard" else 250

    @property
    def follow_up_date(self) -> str:
        return (datetime.strptime(self.registered_on, "%Y-%m-%d").date() + timedelta(days=14)).isoformat()


def validate_learner(values: dict) -> tuple[ Learner | None, str | None]:
    
    learner_id = str(values.get("learner_id", ""))
    name = str(values.get("name", "")).strip()
    programme = str(values.get("programme", ""))
    learner_type = str(values.get("learner_type", ""))
    registered_on = str(values.get("registered_on", ""))

    if not learner_id:
        
        return None, "learner_id is required"
    
    if not name:
        return None, "name is required"
    
    if not programme:
        
        return None, "programme is required"
    
    if learner_type not in {"Standard", "Funded"}:
        
        return None, "learner_type must be Standard or Funded"

    mark_text = str(values.get("quiz_mark", "")).strip()
    try:
       
        mark = int(mark_text)
    
    except (TypeError, ValueError):
        
        return None, "quiz_mark must be a whole number from 0 to 100"
    
    if str(mark) != mark_text and not mark_text.lstrip("+-").isdigit():
        return None, "quiz_mark must be a whole number from 0 to 100"
    
    if mark < 0 or mark > 100:
        return None, "quiz_mark must be from 0 to 100"

    try:
        date.fromisoformat(registered_on)
    except ValueError:
        return None, "registered_on must be a valid YYYY-MM-DD date"

    return Learner(learner_id, name, programme, mark, learner_type, registered_on), None


def money(rands: int) -> str:
    return f"R{rands:,.2f}".replace(",", " ")

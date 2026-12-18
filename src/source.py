"""Read the teacher's unchanged individual CSV files."""
import csv
from pathlib import Path
from datetime import date
from decimal import Decimal

ID="2026201182"
DOMAIN="fitnes"
def source(name):
    path=Path(f"{DOMAIN}_{name}_{ID}.csv")
    with path.open(encoding="utf-8",newline="") as fp:
        return list(csv.DictReader(fp))

def load_sources():
    people=[dict(person_id=int(x["person_id"]),name=x["name"],branch=x["branch"],plan=x["plan"]) for x in source("people")]
    items=[dict(item_id=int(x["item_id"]),title=x["title"],category=x["category"],price=Decimal(x["price"])) for x in source("items")]
    events=[dict(event_id=int(x["event_id"]),person_id=int(x["person_id"]),item_id=int(x["item_id"]),
                 branch=x["branch"],day=date.fromisoformat(x["event_date"]),quantity=int(x["quantity"])) for x in source("events")]
    changes=[dict(person_id=int(x["person_id"]),branch=x["new_branch"],plan=x["new_plan"],
                  day=date.fromisoformat(x["changed_at"])) for x in source("changes")]
    return people,items,events,changes

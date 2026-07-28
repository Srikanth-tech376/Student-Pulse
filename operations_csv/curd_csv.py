from pathlib import Path
import csv

CSV = Path(__file__).resolve().parent.parent / 'student_marks.csv'
FIELDNAMES = ['Student_ID','Name','1st_Language','2nd_Language','3rd_Language','Mathematics','Science','Social']

def read_all():
    if not CSV.exists():
        return []
    with CSV.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def get(student_id):
    for r in read_all():
        if r.get('Student_ID') == student_id:
            return r
    return None

def write_all(records):
    with CSV.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(records)

def add(record):
    records = read_all()
    records.append(record)
    write_all(records)
    return True

def update(student_id, updates):
    records = read_all()
    changed = False
    for r in records:
        if r.get('Student_ID') == student_id:
            r.update(updates)
            changed = True
            break
    if changed:
        write_all(records)
    return changed

def delete(student_id):
    records = [r for r in read_all() if r.get('Student_ID') != student_id]
    write_all(records)
    return True
import sys
from make_passes import load_clean, make_ticket_id


def build_valid_ids(path="registrations.csv"):
    people = load_clean(path)
    return {make_ticket_id(p["email"]): p for p in people}


def check(ticket_id, valid):
    ticket_id = ticket_id.strip().upper()
    if ticket_id in valid:
        p = valid[ticket_id]
        return "VALID: " + p["name"] + " (Year " + p["year"] + ", " + p["branch"] + ")"
    return "INVALID: " + ticket_id + " is not in the registrations list"


if __name__ == "__main__":
    valid = build_valid_ids()
    if len(sys.argv) > 1:
        print(check(sys.argv[1], valid))
    else:
        while True:
            scanned = input("Scan or type an ID (blank to quit): ")
            if not scanned.strip():
                break
            print(check(scanned, valid))
import csv
import hashlib
import os
import qrcode
from PIL import Image, ImageDraw, ImageFont



def load_clean(path):
    people = []
    seen = set()
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            name = (row.get("name") or "").strip().title()
            email = (row.get("email") or "").strip().lower()
            year = (row.get("year") or "").strip()
            branch = (row.get("branch") or "").strip()
            if not (name and email and year and branch):
                continue
            if "@" not in email or "." not in email.split("@")[-1]:
                continue
            if not year.isdigit() or not 1 <= int(year) <= 5:
                continue
            if email in seen:
                continue
            seen.add(email)
            people.append({"name": name, "email": email,
                           "year": year, "branch": branch})
    return people



EVENT = "TES Open Source Workshop"



def make_ticket_id(email):
    text = email + "|" + EVENT
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return "TES-" + digest[:10].upper()



def make_qr(ticket_id, path):
    img = qrcode.make(ticket_id)
    img.save(path)


def get_font(size, bold=False):
    names = ["arialbd.ttf", "arial.ttf"] if bold else ["arial.ttf"]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    return ImageFont.load_default()



def make_pass(p, path):
    W, H = 900, 420
    card = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(card)


    d.rectangle([0, 0, W, 80], fill="#1b2a49")
    d.text((40, 40), "The Enigma Society (TES)", font=get_font(34, True),
           fill="white", anchor="lm")


    size = 52
    font = get_font(size, True)
    while d.textlength(p["name"], font=font) > 500 and size > 16:
        size -= 2
        font = get_font(size, True)
    d.text((40, 150), p["name"], font=font, fill="#111111", anchor="lm")


    d.text((40, 215), EVENT, font=get_font(28), fill="#333333", anchor="lm")
    d.text((40, 265), "Year " + p["year"] + "  |  " + p["branch"],
           font=get_font(26), fill="#333333", anchor="lm")
    d.text((40, 360), p["ticket_id"], font=get_font(26, True),
           fill="#1b2a49", anchor="lm")


    qr = qrcode.make(p["ticket_id"]).get_image().convert("RGB")
    qr = qr.resize((260, 260))
    card.paste(qr, (600, 120))


    card.save(path)



if __name__ == "__main__":
    people = load_clean("registrations.csv")
    os.makedirs("passes", exist_ok=True)
    ids = set()
    for p in people:
        p["ticket_id"] = make_ticket_id(p["email"])
        if p["ticket_id"] in ids:
            raise ValueError("Duplicate ticket ID: " + p["ticket_id"])
        ids.add(p["ticket_id"])
        make_pass(p, "passes/" + p["ticket_id"] + ".png")
    print(len(people), "people,", len(ids), "unique ids")
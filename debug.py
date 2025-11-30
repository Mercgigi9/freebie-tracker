from .config import session
from .dev import Dev
from .company import Company
from .freebie import Freebie

def print_summaries():
    print("DEV COUNT:", session.query(Dev).count())
    print("COMPANY COUNT:", session.query(Company).count())
    print("FREEBIE COUNT:", session.query(Freebie).count())
    for dev in session.query(Dev).all():
        print(dev, "owns:", [f.item_name for f in dev.freebies])

def demo_transfer():
    devs = session.query(Dev).limit(2).all()
    freebie = session.query(Freebie).first()
    if len(devs) >= 2 and freebie:
        giver = next((d for d in devs if d.id == freebie.dev_id), None)
        receiver = next((d for d in devs if d.id != freebie.dev_id), None)
        if giver and receiver:
            print(f"Transferring {freebie.item_name} from {giver.name} to {receiver.name}")
            giver.give_away(freebie, receiver, session=session)
            print("Transfer complete.", freebie)
        else:
            print("Could not find suitable devs for demo transfer.")
    else:
        print("Not enough data to run demo_transfer.")

if __name__ == "__main__":
    print_summaries()
    demo_transfer()
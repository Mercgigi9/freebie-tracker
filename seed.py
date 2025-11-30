from .config import Base, engine, session
from .company import Company
from .dev import Dev
from .freebie import Freebie

def seed():
    Base.metadata.create_all(engine)

    session.query(Freebie).delete()
    session.query(Dev).delete()
    session.query(Company).delete()
    session.commit()

    c1 = Company(name="Octocat Inc.")
    c2 = Company(name="PyWidgets")


    d1 = Dev(name="Alice")
    d2 = Dev(name="Bob")

    session.add_all([c1, c2, d1, d2])
    session.commit()

    
    f1 = Freebie(item_name="Sticker", value=1, dev_id=d1.id, company_id=c1.id)
    f2 = Freebie(item_name="T-Shirt", value=25, dev_id=d1.id, company_id=c2.id)
    f3 = Freebie(item_name="Mug", value=10, dev_id=d2.id, company_id=c1.id)
    session.add_all([f1, f2, f3])
    session.commit()

    print("Seeding complete.")

if __name__ == "__main__":
    seed()
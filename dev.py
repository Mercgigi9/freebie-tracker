# ...existing code...
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from .config import Base

class Dev(Base):
    __tablename__ = 'devs'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)

    freebies = relationship("Freebie", back_populates="dev", cascade="all, delete-orphan")

    def received_one(self, item_name: str, case_sensitive: bool = True) -> bool:
        """Return True if any freebie owned by this dev has the provided item_name."""
        if not case_sensitive:
            item_name = item_name.lower()
            return any(getattr(freebie, "item_name", "").lower() == item_name for freebie in self.freebies)
        return any(getattr(freebie, "item_name", "") == item_name for freebie in self.freebies)

    def give_away(self, freebie_instance, new_dev_instance, session=None):
        """Transfer the freebie to another dev. Validate ownership and types."""
        if session is None:
            from .config import session

    
        freebie_dev_id = getattr(freebie_instance, "dev_id", None)
        if freebie_dev_id != self.id:
            raise ValueError(f"{self.name} does not own {getattr(freebie_instance, 'item_name', 'this freebie')}")


        if not hasattr(new_dev_instance, "id"):
            raise TypeError("new_dev_instance must be a Dev instance")

        freebie_instance.dev = new_dev_instance
        session.add(freebie_instance)
        session.commit()
        return freebie_instance

    def __repr__(self):
        return f"<Dev id={self.id} name='{self.name}'>"
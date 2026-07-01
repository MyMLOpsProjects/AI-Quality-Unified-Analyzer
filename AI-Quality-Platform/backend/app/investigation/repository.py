from sqlalchemy.orm import Session

from app.investigation.model import Investigation


class InvestigationRepository:

    @staticmethod
    def save(db: Session, investigation: Investigation):

        db.add(investigation)

        db.commit()

        db.refresh(investigation)

        return investigation
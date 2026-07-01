from abc import ABC, abstractmethod

from sqlalchemy.orm import Session


class BaseAgent(ABC):

    @abstractmethod
    def analyze(self, db: Session):
        pass
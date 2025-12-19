from app.db.base import Base
from app.models.client import Client
from app.models.process import Process
from app.models.petition import Petition
from app.models.defense import Defense


def init_db(engine):
    Base.metadata.create_all(bind=engine)
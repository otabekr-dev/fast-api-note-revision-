from db.database import Base, engine
from db.models import User, Note

Base.metadata.create_all(bind=engine)
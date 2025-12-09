import os
from sqlalchemy import create_engine, Column, Integer, String, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///./outfitme.db')

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    tg_id = Column(Integer, unique=True, index=True)
    name = Column(String, nullable=True)
    city = Column(String, nullable=True)

class Item(Base):
    __tablename__ = 'items'
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, index=True)
    category = Column(String, index=True)
    style = Column(String, index=True)  # new: style field (casual, sport, classic...)
    image_front = Column(String)
    image_back = Column(String)
    description = Column(Text)
    thermo_min = Column(Integer)
    thermo_max = Column(Integer)
    meta = Column(JSON)

def init_db():
    Base.metadata.create_all(bind=engine)

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

Base = declarative_base()


class FoodCategory(str, enum.Enum):
    BEVERAGE = "beverage"
    PRODUCE = "produce"
    MEAT = "meat"
    CONDIMENTS = "condiments"
    FAT = "fat"
    MICROWAVABLE_FOODS = "microwavable_foods"
    BREAD = "bread"
    DAIRY = "dairy"
    EGG = "egg"


class Fridge(Base):
    __tablename__ = "fridges"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    location = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    foods = relationship("Food", back_populates="fridge", cascade="all, delete-orphan")
    freezers = relationship("Freezer", back_populates="fridge", cascade="all, delete-orphan")


class Freezer(Base):
    __tablename__ = "freezers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    fridge_id = Column(Integer, ForeignKey("fridges.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    fridge = relationship("Fridge", back_populates="freezers")
    foods = relationship("Food", back_populates="freezer", cascade="all, delete-orphan")


class Food(Base):
    __tablename__ = "foods"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(SQLEnum(FoodCategory), nullable=False)
    quantity = Column(Integer, default=1)
    expiry_date = Column(DateTime, nullable=True)
    fridge_id = Column(Integer, ForeignKey("fridges.id"), nullable=True)
    freezer_id = Column(Integer, ForeignKey("freezers.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    fridge = relationship("Fridge", back_populates="foods")
    freezer = relationship("Freezer", back_populates="foods")


# models/structure.py
from sqlalchemy import Column, Integer, String, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from database.engine import Base

class Structure(Base):
    __tablename__ = "structures"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    description = Column(String, nullable=True)
    geometry = Column(JSON, nullable=False)  # GeoJSON or custom format
    created_at = Column(String, server_default="now()")
    updated_at = Column(String, server_default="now()", onupdate="now()")

    elements = relationship("Element", back_populates="structure")

class Element(Base):
    __tablename__ = "elements"
    id = Column(Integer, primary_key=True, index=True)
    structure_id = Column(Integer, ForeignKey("structures.id"))
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)  # e.g., beam, column
    material = Column(String, nullable=False)
    dimensions = Column(JSON, nullable=False)  # e.g., {"length": 5.0, "width": 0.3}
    load = Column(JSON, nullable=True)  # e.g., {"dead": 10.0, "live": 5.0}
    analysis_result = Column(JSON, nullable=True)

    structure = relationship("Structure", back_populates="elements")

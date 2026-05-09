# schemas/structure.py
from pydantic import BaseModel, Field
from typing import List, Optional, Dict

class ElementBase(BaseModel):
    name: str
    type: str
    material: str
    dimensions: Dict[str, float]
    load: Optional[Dict[str, float]] = None

class ElementCreate(ElementBase):
    pass

class Element(ElementBase):
    id: int
    structure_id: int
    analysis_result: Optional[Dict] = None

    class Config:
        orm_mode = True

class StructureBase(BaseModel):
    name: str
    description: Optional[str] = None
    geometry: Dict

class StructureCreate(StructureBase):
    elements: Optional[List[ElementCreate]] = None

class Structure(StructureBase):
    id: int
    elements: List[Element] = []

    class Config:
        orm_mode = True

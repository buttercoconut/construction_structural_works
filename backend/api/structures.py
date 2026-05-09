# api/structures.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database.engine import get_db
from models.structure import Structure, Element
from schemas.structure import StructureCreate, Structure, Element as ElementSchema
from services.analysis import analyze_element

router = APIRouter(prefix="/structures", tags=["structures"])

@router.post("/", response_model=Structure, status_code=status.HTTP_201_CREATED)
def create_structure(structure_in: StructureCreate, db: Session = Depends(get_db)):
    # Check duplicate name
    existing = db.query(Structure).filter(Structure.name == structure_in.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Structure name already exists")
    structure = Structure(name=structure_in.name, description=structure_in.description, geometry=structure_in.geometry)
    db.add(structure)
    db.flush()  # get id
    # Add elements if provided
    if structure_in.elements:
        for el_in in structure_in.elements:
            element = Element(
                structure_id=structure.id,
                name=el_in.name,
                type=el_in.type,
                material=el_in.material,
                dimensions=el_in.dimensions,
                load=el_in.load,
            )
            # Run analysis
            element.analysis_result = analyze_element(el_in.dict())
            db.add(element)
    db.commit()
    db.refresh(structure)
    return structure

@router.get("/", response_model=List[Structure])
def list_structures(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(Structure).offset(skip).limit(limit).all()

@router.get("/{structure_id}", response_model=Structure)
def get_structure(structure_id: int, db: Session = Depends(get_db)):
    structure = db.query(Structure).filter(Structure.id == structure_id).first()
    if not structure:
        raise HTTPException(status_code=404, detail="Structure not found")
    return structure

# Additional CRUD for elements could be added similarly

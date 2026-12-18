from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.table import Table
from app.schemas.table import (
    TableCreate,
    TableUpdate,
    TableResponse,
)

router = APIRouter(
    prefix="/tables",
    tags=["Tables"]
)


# CREATE TABLE
@router.post(
    "/",
    response_model=TableResponse,
    status_code=status.HTTP_201_CREATED
)
def create_table(
    table: TableCreate,
    db: Session = Depends(get_db)
):
    new_table = Table(**table.model_dump())

    db.add(new_table)
    db.commit()
    db.refresh(new_table)

    return new_table

# GET ALL TABLES
@router.get("/", response_model=list[TableResponse])
def get_tables(
    db: Session = Depends(get_db)
):
    return db.query(Table).all()

# GET TABLE BY ID
@router.get("/{table_id}", response_model=TableResponse)
def get_table(
    table_id: UUID,
    db: Session = Depends(get_db)
):
    table = db.query(Table).filter(
        Table.id == table_id
    ).first()

    if not table:
        raise HTTPException(
            status_code=404,
            detail="Table not found"
        )

    return table

# UPDATE TABLE
@router.put("/{table_id}", response_model=TableResponse)
def update_table(
    table_id: UUID,
    table_data: TableUpdate,
    db: Session = Depends(get_db)
):
    table = db.query(Table).filter(
        Table.id == table_id
    ).first()

    if not table:
        raise HTTPException(
            status_code=404,
            detail="Table not found"
        )

    update_data = table_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(table, key, value)

    db.commit()
    db.refresh(table)

    return table

# DELETE TABLE
@router.delete("/{table_id}")
def delete_table(
    table_id: UUID,
    db: Session = Depends(get_db)
):
    table = db.query(Table).filter(
        Table.id == table_id
    ).first()

    if not table:
        raise HTTPException(
            status_code=404,
            detail="Table not found"
        )

    db.delete(table)
    db.commit()

    return {
        "success": True,
        "message": "Table deleted successfully"
    }

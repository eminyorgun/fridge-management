from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app import database, models, schemas

app = FastAPI(
    title="Fridge Management API",
    description="API for managing fridges, freezers, and food items",
    version="1.0.0"
)


# Initialize database on startup
@app.on_event("startup")
async def startup():
    database.init_db()


# Health check endpoint
@app.get("/")
async def root():
    return {"message": "Fridge Management API"}


# ==================== FOOD ENDPOINTS ====================

@app.post("/foods", response_model=schemas.FoodResponse, status_code=status.HTTP_201_CREATED)
def create_food(food: schemas.FoodCreate, db: Session = Depends(database.get_db)):
    """Add a new food item"""
    # Validate that food is either in fridge or freezer, not both
    if food.fridge_id and food.freezer_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Food cannot be in both fridge and freezer"
        )
    
    # Validate that at least one location is specified
    if not food.fridge_id and not food.freezer_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Food must be in either fridge or freezer"
        )
    
    # Validate fridge exists if specified
    if food.fridge_id:
        fridge = db.query(models.Fridge).filter(models.Fridge.id == food.fridge_id).first()
        if not fridge:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Fridge with id {food.fridge_id} not found"
            )
    
    # Validate freezer exists if specified
    if food.freezer_id:
        freezer = db.query(models.Freezer).filter(models.Freezer.id == food.freezer_id).first()
        if not freezer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Freezer with id {food.freezer_id} not found"
            )
    
    db_food = models.Food(**food.dict())
    db.add(db_food)
    db.commit()
    db.refresh(db_food)
    return db_food


@app.get("/foods", response_model=List[schemas.FoodResponse])
def get_foods(
    skip: int = 0,
    limit: int = 100,
    fridge_id: Optional[int] = None,
    freezer_id: Optional[int] = None,
    category: Optional[str] = None,
    db: Session = Depends(database.get_db)
):
    """Get all food items with optional filters"""
    query = db.query(models.Food)
    
    if fridge_id:
        query = query.filter(models.Food.fridge_id == fridge_id)
    if freezer_id:
        query = query.filter(models.Food.freezer_id == freezer_id)
    if category:
        try:
            category_enum = models.FoodCategory(category.lower())
            query = query.filter(models.Food.category == category_enum)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid category: {category}"
            )
    
    foods = query.offset(skip).limit(limit).all()
    return foods


@app.get("/foods/{food_id}", response_model=schemas.FoodResponse)
def get_food(food_id: int, db: Session = Depends(database.get_db)):
    """Get a specific food item by ID"""
    food = db.query(models.Food).filter(models.Food.id == food_id).first()
    if not food:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Food with id {food_id} not found"
        )
    return food


@app.put("/foods/{food_id}", response_model=schemas.FoodResponse)
def update_food(food_id: int, food_update: schemas.FoodUpdate, db: Session = Depends(database.get_db)):
    """Update a food item"""
    db_food = db.query(models.Food).filter(models.Food.id == food_id).first()
    if not db_food:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Food with id {food_id} not found"
        )
    
    # Validate fridge exists if specified
    if food_update.fridge_id is not None:
        fridge = db.query(models.Fridge).filter(models.Fridge.id == food_update.fridge_id).first()
        if not fridge:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Fridge with id {food_update.fridge_id} not found"
            )
    
    # Validate freezer exists if specified
    if food_update.freezer_id is not None:
        freezer = db.query(models.Freezer).filter(models.Freezer.id == food_update.freezer_id).first()
        if not freezer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Freezer with id {food_update.freezer_id} not found"
            )
    
    # Validate that food is not in both fridge and freezer
    final_fridge_id = food_update.fridge_id if food_update.fridge_id is not None else db_food.fridge_id
    final_freezer_id = food_update.freezer_id if food_update.freezer_id is not None else db_food.freezer_id
    
    if final_fridge_id and final_freezer_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Food cannot be in both fridge and freezer"
        )
    
    # Update food attributes
    update_data = food_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_food, field, value)
    
    db.commit()
    db.refresh(db_food)
    return db_food


@app.delete("/foods/{food_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_food(food_id: int, db: Session = Depends(database.get_db)):
    """Delete a food item"""
    db_food = db.query(models.Food).filter(models.Food.id == food_id).first()
    if not db_food:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Food with id {food_id} not found"
        )
    
    db.delete(db_food)
    db.commit()
    return None


# ==================== FRIDGE ENDPOINTS ====================

@app.post("/fridges", response_model=schemas.FridgeResponse, status_code=status.HTTP_201_CREATED)
def create_fridge(fridge: schemas.FridgeCreate, db: Session = Depends(database.get_db)):
    """Create a new fridge"""
    db_fridge = models.Fridge(**fridge.dict())
    db.add(db_fridge)
    db.commit()
    db.refresh(db_fridge)
    return db_fridge


@app.get("/fridges", response_model=List[schemas.FridgeResponse])
def get_fridges(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    """Get all fridges"""
    fridges = db.query(models.Fridge).offset(skip).limit(limit).all()
    return fridges


@app.get("/fridges/{fridge_id}", response_model=schemas.FridgeResponse)
def get_fridge(fridge_id: int, db: Session = Depends(database.get_db)):
    """Get a specific fridge by ID"""
    fridge = db.query(models.Fridge).filter(models.Fridge.id == fridge_id).first()
    if not fridge:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Fridge with id {fridge_id} not found"
        )
    return fridge


# ==================== FREEZER ENDPOINTS ====================

@app.post("/freezers", response_model=schemas.FreezerResponse, status_code=status.HTTP_201_CREATED)
def create_freezer(freezer: schemas.FreezerCreate, db: Session = Depends(database.get_db)):
    """Create a new freezer"""
    # Validate fridge exists
    fridge = db.query(models.Fridge).filter(models.Fridge.id == freezer.fridge_id).first()
    if not fridge:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Fridge with id {freezer.fridge_id} not found"
        )
    
    db_freezer = models.Freezer(**freezer.dict())
    db.add(db_freezer)
    db.commit()
    db.refresh(db_freezer)
    return db_freezer


@app.get("/freezers", response_model=List[schemas.FreezerResponse])
def get_freezers(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    """Get all freezers"""
    freezers = db.query(models.Freezer).offset(skip).limit(limit).all()
    return freezers


@app.get("/freezers/{freezer_id}", response_model=schemas.FreezerResponse)
def get_freezer(freezer_id: int, db: Session = Depends(database.get_db)):
    """Get a specific freezer by ID"""
    freezer = db.query(models.Freezer).filter(models.Freezer.id == freezer_id).first()
    if not freezer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Freezer with id {freezer_id} not found"
        )
    return freezer


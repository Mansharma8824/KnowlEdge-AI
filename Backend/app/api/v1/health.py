from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from app.database.session import get_db

router = APIRouter(tags=['Health'])


@router.get("/health")
async def health_check():
    return {
        "status" : "success",
        "message": "KnowlEdge AI api runing"
    }
    
@router.get("/health/db")
async def db_health_check(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(text("SELECT 1"))
        result.scalar_one()
        
        return {
            "status": "success",
            "database": "connected"
        }
    except SQLAlchemyError:
        raise HTTPException(
            status_code= 503,
            detail={
                "status": "error",
                "database": "unavailable"                
            }
        )
    
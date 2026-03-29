from fastapi import Depends, HTTPException, APIRouter
from fastapi.responses import HTMLResponse
from backend.models_pydantic import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from backend.database import get_db, User_bd








router = APIRouter(prefix="/users", tags=["users"])






@router.post("/ident_and_create_user")
async def check_any_add(user_state: User, db: AsyncSession =  Depends(get_db)):
    result = await db.execute(select(User_bd).where(User_bd.ident == user_state.ident))
    existing_user = result.scalar_one_or_none()

    if existing_user:
        return{"message": "Далбаебина ты уже БЫЛ зареган"}
    
    new_user = User_bd(
        ident=user_state.ident,
        name=user_state.name,
        model_bike=user_state.model_bike

    )
    db.add(new_user)

    await db.commit()
    
    return{"message": "Далбаебина поздравляю, ты зареган!"}

            
    





@router.get("/check_my_name/{telegram_id}")
async def check_my_name(telegram_id: int, db: AsyncSession =  Depends(get_db)):
    result = await db.execute(select(User_bd).where(User_bd.ident == telegram_id))
    existing_user = result.scalar_one_or_none()
    if existing_user:
        return{"message": existing_user.name}
    else: 
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Пользователь не найден")


    




@router.put("/edit_name_user")
async def edit_user(user_e: User, db: AsyncSession =  Depends(get_db)):
    result = await db.execute(select(User_bd).where(User_bd.ident == user_e.ident))
    existing_user = result.scalar_one_or_none()
    if not existing_user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    existing_user.name = user_e.name
    await db.commit()

    return{"message":user_e.name}


@router.get("/map", response_class=HTMLResponse)
async def get_map():
    with open("miniapp/index.html", "r", encoding="utf-8") as f:
        html = f.read()
    return HTMLResponse(content=html, media_type="text/html; charset=utf-8")

@router.get("/profile/{telegram_id}")
async def get_name_indx(telegram_id: int,   db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User_bd).where(User_bd.ident == telegram_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"name": user.name, "model_bike": user.model_bike}

    




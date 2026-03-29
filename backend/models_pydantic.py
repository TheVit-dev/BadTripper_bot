from pydantic import BaseModel

class User(BaseModel):
    ident: int  
    name: str
    model_bike: str


class User_id(BaseModel):
    ident: int


class Location_data(BaseModel):
    user_id: int
    lat: float
    lng: float
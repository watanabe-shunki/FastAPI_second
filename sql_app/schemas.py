from pydantic import BaseModel, Field
import datetime

class Create_User(BaseModel):
    username: str = Field(max_length=12)

class User(Create_User):
    user_id: int
    
    class Config:
        orm_mode = True

class Create_Room(BaseModel):
    room_name: str = Field(max_length=12)
    capacity: int

class Room(Create_Room):
    room_id: int
    class Config:
        orm_mode = True

class Create_booking(BaseModel):
    user_id: int
    room_id: int
    booked_num: int
    start_datetime: datetime.datetime
    end_datetime: datetime.datetime

class Booking(Create_booking):
    booking_id: int
    
    class Config:
        orm_mode = True
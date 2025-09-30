from sqlalchemy import column, Integer, String, Datetime, ForeignKey
from .database import Base

class User(Base):
    __tablename__ = "users"
    user_id = column(Integer, primary_key=True, index=True) # index=True（内部的に検索を高速にする）
    username = column(String, unique=False, index=True) # unique=False（重複OK）：True（重複不可）
    
class Room(Base):
    __tablename__ = "rooms"
    room_id = column(Integer, primary_key=True, index=True)
    room_name = column(String, unique=False, index=True)
    capacity = column(Integer)
    
class Booking(Base):
    __tablename__ = "bookings"
    booking_id = column(Integer, primary_key=True, index=True)
    # ondelete="SET NULL"：親テーブルのレコード削除時にどう振舞うか？SETNULLの場合、親を削除したら子の外部キーも削除（NULLに）する, 
    # nullabel=FalseはNULLを許さないという制約をつける。しかし↑の内容では親のデータが削除されたらこのデータも削除する（NULLにする）ということにあるがその場合、ここがFalseだとロジックが破綻いていることになるの一旦講座通りの実装ではなくなるが"True"で進める
    user_id = column(Integer, ForeignKey("User.user_id", ondelete="SET NULL"), nullabel=True)
    room_id = column(Integer, ForeignKey("Room.room_id", ondelete="SET NULL"), nullabel=True)
    booking_num = column(Integer)
    start_datetime = column(Datetime, nullabel=True)
    end_datetime = column(Datetime, nullable=True)
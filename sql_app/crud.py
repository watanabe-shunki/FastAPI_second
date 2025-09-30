from sqlalchemy.orm import Session
from . import models, schemas
from fastapi import HTTPException

# ユーザー一覧取
"""
limit(limit).all()：リスト型でデータを引数で受け取ったlimit変数分取得する。all()をつけないとquery型で取得することになる
offset(skip)：取得したデータの最初の行から引数に指定した値分をスキップする
⇒ 例）offset(10)：結果の最初の10行をスキップする  
"""
def users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

# 会議室一覧取得
def rooms(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Room).offset(skip).limit(limit).all()

# 予約一覧を取得
def bookkings(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Booking).offset(skip).limit(limit).all()

# ユーザー登録
def create_user(db: Session, user: schemas.User):
    db_user = models.User(username = user.username)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# 会議室登録
def create_room(db: Session, room: schemas.Room):
    db_room = models.Room(roomname = room.room_name, capacity = room.capacity)
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room

# 予約登録
# models.Booking.room_id：実データを指す式オブジェクト
def create_booking(db: Session, booking: schemas.Booking):
    db_booked = db.query(models.Booking).\
        filter(models.Booking.room_id == booking.room_id).\
        filter(models.Booking.start_datetime < booking.end_datetime).\
        filter(models.Booking.end_datetime > booking.start_datetime).\
        all()
    
    if db_booked == 0:
        db_booking = models.Booking(
                user_id = booking.user_id,
                room_id = booking.room_id,
                booked_num = booking.booked_num,
                start_datetime = booking.start_datetime,
                end_datetime = booking.end_datetime
        )
        db.add(db_booking)
        db.commit()
        db.refresh(db_booking)
        return db_booking
    else:
        raise HTTPException(status_code=404, detail="Already Booked")
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import date

app = FastAPI()

class Coupon(BaseModel):
    code: str
    discount: float
    expiry_date: date
    is_redeemed: bool = False
    assigned_to: Optional[str] = None

class User(BaseModel):
    user_id: str
    name: str
    coupons: List[str] = []

coupons_db: List[Coupon] = []
users_db: List[User] = []

@app.post("/coupons/", response_model=Coupon)
def create_coupon(coupon: Coupon):
    if any(c.code == coupon.code for c in coupons_db):
        raise HTTPException(status_code=400, detail="Coupon code already exists.")
    coupons_db.append(coupon)
    return coupon

@app.get("/coupons/", response_model=List[Coupon])
def list_coupons():
    return coupons_db

@app.post("/users/", response_model=User)
def register_user(user: User):
    if any(u.user_id == user.user_id for u in users_db):
        raise HTTPException(status_code=400, detail="User ID already exists.")
    users_db.append(user)
    return user

@app.post("/assign/")
def assign_coupon(code: str, user_id: str):
    coupon = next((c for c in coupons_db if c.code == code and c.assigned_to is None), None)
    user = next((u for u in users_db if u.user_id == user_id), None)
    if not coupon or not user:
        raise HTTPException(status_code=404, detail="Coupon or user not found, or coupon already assigned.")
    coupon.assigned_to = user_id
    user.coupons.append(code)
    return {"message": f"Coupon {code} assigned to {user.name}."}

@app.post("/redeem/")
def redeem_coupon(user_id: str, code: str):
    user = next((u for u in users_db if u.user_id == user_id), None)
    coupon = next((c for c in coupons_db if c.code == code and c.assigned_to == user_id), None)
    if not user or not coupon:
        raise HTTPException(status_code=404, detail="User or coupon not found, or coupon not assigned to user.")
    if coupon.is_redeemed:
        raise HTTPException(status_code=400, detail="Coupon already redeemed.")
    if date.today() > coupon.expiry_date:
        raise HTTPException(status_code=400, detail="Coupon expired.")
    coupon.is_redeemed = True
    return {"message": f"Coupon {code} redeemed for {coupon.discount}% discount."}

@app.get("/report/")
def report():
    report_list = []
    for coupon in coupons_db:
        status = "Expired" if date.today() > coupon.expiry_date else ("Redeemed" if coupon.is_redeemed else "Available")
        report_list.append({
            "code": coupon.code,
            "discount": coupon.discount,
            "expiry_date": coupon.expiry_date,
            "status": status,
            "assigned_to": coupon.assigned_to or "Unassigned"
        })
    return report_list

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: str):
    user = next((u for u in users_db if u.user_id == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    return user

@app.get("/coupons/{code}", response_model=Coupon)
def get_coupon(code: str):
    coupon = next((c for c in coupons_db if c.code == code), None)
    if not coupon:
        raise HTTPException(status_code=404, detail="Coupon not found.")
    return coupon

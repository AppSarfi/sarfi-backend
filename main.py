from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import math

app = FastAPI(title="منصة صرفي API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db = {"total_donations": 0.0, "transactions_count": 0}

class DonationRequest(BaseModel):
    invoice_amount: float
    change_amount: float
    charity_id: str

@app.get("/")
def home():
    return {"status": "online", "message": "سيرفر صرفي السحابي يعمل بنجاح"}

@app.post("/confirm-donation")
def confirm_donation(donation: DonationRequest):
    db["total_donations"] += donation.change_amount
    db["transactions_count"] += 1
    return {"success": True, "current_pool": db["total_donations"]}

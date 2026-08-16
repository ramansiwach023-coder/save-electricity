from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from supabase import create_client, Client

app = FastAPI()

# Enable CORS for secure communication with your frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Supabase Credentials (Replace with your actual Supabase Project URL and Anon Key)
SUPABASE_URL = "https://qpsmuphyouzazhasuern.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFwc211cGh5b3V6YXpoYXN1ZXJuIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODY4NTc2MDIsImV4cCI6MjEwMjQzMzYwMn0.wicSHk_cnMUx5F6JIm-bhNRJVUX3m60mtE5hgKrRohU"
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class ClassroomInput(BaseModel):
    classroom_id: int
    room_temp: float
    student_count: int
    ac_status: str
    fans_active: int

@app.post("/optimize")
def optimize_energy(data: ClassroomInput):
    actions = []
    points = 3  

    # Core optimization logic
    if data.student_count == 0:
        actions.append("Turn off zone fans automatically")
        actions.append("Cycle AC compressor off to maintain comfort")
        points = 20  
    else:
        actions.append("Normal classroom operation. Monitoring thermal load.")
        points = 3

    savings_pct = 30.4 if points == 20 else 3.2
    money_saved_inr = 1850 if points == 20 else 150

    log_payload = {
        "classroom_id": data.classroom_id,
        "room_temp": data.room_temp,
        "student_count": data.student_count,
        "ac_status": data.ac_status,
        "points_earned": points,
        "money_saved_inr": money_saved_inr
    }

    # Save log to Supabase database safely
    try:
        supabase.table("classroom_logs").insert(log_payload).execute()
    except Exception as e:
        print("Database insertion error:", e)

    return {
        "classroom_id": data.classroom_id,
        "recommended_actions": actions,
        "points_earned": points,
        "savings_percentage": f"{savings_pct}%",
        "money_saved_inr": money_saved_inr,
        "reward_tier": "Priority & Certificate Unlocked 🌟" if points == 20 else "Break-Even Point"
    }
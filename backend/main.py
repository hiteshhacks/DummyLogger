from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer
from auth import verify_token
from database import supabase

app = FastAPI()
security = HTTPBearer()

@app.get("/")
def home():
    return {"message": "Server Running"}

@app.get("/admin")
def admin_route(credentials=Depends(security)):
    token = credentials.credentials
    user = verify_token(token)

    response = supabase.table("profiles") \
        .select("role") \
        .eq("id", user["sub"]) \
        .single() \
        .execute()

    if response.data["role"] != "admin":
        raise HTTPException(status_code=403, detail="Access Denied")

    return {"message": "Welcome Admin"}

@app.get("/user")
def user_route(credentials=Depends(security)):
    token = credentials.credentials
    user = verify_token(token)

    response = supabase.table("profiles") \
        .select("role") \
        .eq("id", user["sub"]) \
        .single() \
        .execute()

    if response.data["role"] != "user":
        raise HTTPException(status_code=403, detail="Access Denied")

    return {"message": "Welcome User"}
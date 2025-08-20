from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import file_handler

app = FastAPI()



{
  "name": "Alice",
  "company": "Google",
  "position": "Software Engineer",
  "status": "pending"
}



class JobApplication(BaseModel):
    name: str     
    company: str
    position: str
    status: str     


applications_db = file_handler.load_data()


@app.post("/applications/")
def add_application(app_data: JobApplication):
    if app_data.name in applications_db:
        raise HTTPException(status_code=400, detail="Application already exists")

    applications_db[app_data.name] = {
        "company": app_data.company,
        "position": app_data.position,
        "status": app_data.status
    }

    try:
        file_handler.save_data(applications_db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {"message": "Application added", "data": applications_db[app_data.name]}


@app.get("/applications/")
def get_applications():
    if not applications_db:
        raise HTTPException(status_code=404, detail="No applications found")
    return applications_db


@app.get("/applications/search")
def search_applications(status: str):
    try:
        results = {name: data for name, data in applications_db.items() if data["status"].lower() == status.lower()}
        if not results:
            raise HTTPException(status_code=404, detail="No applications found with that status")
        return results
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid search request")

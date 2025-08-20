from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI()


{
  "name": "John",
  "phone": "123456789",
  "email": "john@example.com"
}



class Contact(BaseModel):
    name: str
    phone: str
    email: str


contacts_db = {}


@app.post("/contacts/")
def create_contact(contact: Contact):
    """Add a new contact"""
    if contact.name in contacts_db:
        raise HTTPException(status_code=400, detail="Contact already exists")

    contacts_db[contact.name] = {
        "phone": contact.phone,
        "email": contact.email
    }
    return {"message": "Contact added successfully", "data": contacts_db[contact.name]}


@app.get("/contacts/")
def get_contact(name: str = Query(..., description="Search by name")):
    """Get contact details by query parameter"""
    if name not in contacts_db:
        raise HTTPException(status_code=404, detail="Contact not found")
    return {name: contacts_db[name]}


@app.post("/contacts/{name}")
def update_contact(name: str, contact: Contact):
    """Update contact info using path parameter"""
    if name not in contacts_db:
        raise HTTPException(status_code=404, detail="Contact not found")

    contacts_db[name] = {
        "phone": contact.phone,
        "email": contact.email
    }
    return {"message": "Contact updated successfully", "data": contacts_db[name]}


@app.delete("/contacts/{name}")
def delete_contact(name: str):
    """Delete a contact using path parameter"""
    if name not in contacts_db:
        raise HTTPException(status_code=404, detail="Contact not found")

    del contacts_db[name]
    return {"message": f"Contact '{name}' deleted successfully"}

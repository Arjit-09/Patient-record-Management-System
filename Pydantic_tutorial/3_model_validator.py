from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict

class Patient(BaseModel):
    
    name: str
    email: EmailStr
    age: int
    weight: float
    married:bool
    allergies: List[str]
    contact_details:Dict[str, str]
    
    @model_validator(mode="after")
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patient older than 60 must have an emergency contact')
        
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.email)
    print('inserted')
    

    
patient_info = {'name':"Arjit Sharma", "age":80, "email":"sharmaarjit813@sbi.com", "weight":80.0 ,"married":False, "allergies":["corona", "cough", "cancer"], "contact_details":{"contact_no":"8920856958","git_hub":"Arjit@09","emergency":"234332323"}}

patient_1 = Patient(**patient_info)

insert_patient_data(patient_1)
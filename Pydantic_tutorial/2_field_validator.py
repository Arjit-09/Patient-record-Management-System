from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email:EmailStr
    age: int
    weight: float
    married:bool 
    allergies:List[str]
    contact_details: Dict[str, str]
    
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
    
        valid_domains = ["hdfc.com", "sbi.com"]
        domain_name = value.split("@")[-1]
        if domain_name not in valid_domains:
            raise ValueError("Not a valid domain")
        
        return value
    
    @field_validator('name')
    @classmethod
    def name_validator(cls, value):
        return value.upper()

    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100')
    
    
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.email)
    print('inserted')
    

    
patient_info = {'name':"Arjit Sharma", "age":23, "email":"sharmaarjit813@sbi.com", "weight":80.0 ,"married":False, "allergies":["corona", "cough", "cancer"], "contact_details":{"contact_no":"8920856958","git_hub":"Arjit@09"}}

patient_1 = Patient(**patient_info)

insert_patient_data(patient_1)
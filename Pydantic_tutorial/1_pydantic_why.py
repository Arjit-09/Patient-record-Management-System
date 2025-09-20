from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str ,Field(max_length =50 , title="Name of patient", description="Add the name of the patient", examples=["prakriti sharma","arjit sharma"])]
    age: int = Field(gt=0 , lt=120)
    email: EmailStr
    linkedIn_url: AnyUrl
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description="is the patient is married or not")]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_lenght=5)]
    contact_details: Dict[str, str]
    
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print('inserted')
    
def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('inserted')
    
patient_info = {'name':"Arjit Sharma", "age":23, "email":"sharmaarjit813@gmail.com","linkedIn_url":"http://linked.com/134", "weight":80.0 , "allergies":["corona", "cough", "cancer"], "contact_details":{"contact_no":"8920856958","git_hub":"Arjit@09"}}

patient_1 = Patient(**patient_info)

insert_patient_data(patient_1)
update_patient_data(patient_1)

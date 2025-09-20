from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):
    
    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool
    allergies: List[str]
    contact_details:Dict[str, str]
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
        
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.email)
    print('BMI', patient.bmi)
    print('inserted')
    

    
patient_info = {'name':"Arjit Sharma", "age":80, "email":"sharmaarjit813@sbi.com", "weight":82.0 ,"height":1.76,"married":False, "allergies":["corona", "cough", "cancer"], "contact_details":{"contact_no":"8920856958","git_hub":"Arjit@09","emergency":"234332323"}}

patient_1 = Patient(**patient_info)

insert_patient_data(patient_1)
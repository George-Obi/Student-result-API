from sqlalchemy import Column, String
from database import Base
import json

class StudentResult(Base):
    __tablename__= "students"

    matric_no= Column(String, primary_key= True, index= True)
    name= Column(String, nullable=False)
    subjects= Column(String, nullable= False)

    def set_subjects(self, subjects_dict):
        self.subjects= json.dumps(subjects_dict)

    def get_subjects(self):
        return json.loads(self.subjects)
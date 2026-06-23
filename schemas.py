from pydantic import BaseModel

class StudentResultSchema(BaseModel):
    name: str
    matric_no: str
    subjects: dict

    class config:
        from_attributes= True
        
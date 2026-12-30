from pydantic import BaseModel, ValidationError, ConfigDict


class AIResponse(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    name: str
    age: int
    email: str
    skills: list[str]


ai_output = {
    "name": "Rohini",
    "age": "25",
    "email": "rohini@gmail.com",
    "skills": ["Python", "AI", "Machine Learning"]
}


# Validate and retry
try:
    result = AIResponse(**ai_output)

except ValidationError:
    print("Invalid JSON detected!")
    print("Attempting to repair...")

    ai_output["age"] = 25

    try:
        result = AIResponse(**ai_output)
        print("JSON repaired successfully!")

    except ValidationError as e:
        print("Repair failed!")
        print(e)


if 'result' in locals():
    print(result.model_dump_json(indent=4))
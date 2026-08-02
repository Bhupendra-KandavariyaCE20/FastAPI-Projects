from pydantic import BaseModel, EmailStr, Field

# Child Model 1
class Location(BaseModel):
    city: str
    country: str = "USA"
    coordinates: tuple[float, float] | None = None

# Child Model 2
class Role(BaseModel):
    title: str
    department: str

# Parent Model
class Employee(BaseModel):
    id: int
    email: EmailStr
    location: Location                     # Single nested model
    roles: list[Role]                      # List of nested models
    manager: "Employee | None" = None      # Self-referencing nested model

# Parsing raw nested dictionary
raw_data = {
    "id": 101,
    "email": "sarah@example.com",
    "location": {
        "city": "Austin",
        "coordinates": (30.2672, -97.7431)
    },
    "roles": [
        {"title": "DevOps Engineer", "department": "Infrastructure"},
        {"title": "Team Lead", "department": "Engineering"}
    ]
}

employee = Employee.model_validate(raw_data)

# Access nested fields cleanly with dot notation
print(employee.location.city)          # Output: Austin
print(employee.roles[0].title)         # Output: DevOps Engineer

from sqlmodel import SQLModel

class HeroCreate(SQLModel):
    name: str
    secret_name: str
    age: int | None = None
    team_id: int | None = None  # Add this for team relationship

class HeroUpdate(SQLModel):  # ADD THIS CLASS
    name: str | None = None
    secret_name: str | None = None
    age: int | None = None
    team_id: int | None = None
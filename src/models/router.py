from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from typing import Annotated
from sqlmodel import select


from . import schemas
from .data import get_session
from .models import Hero, Team  # ← Add this import
from sqlmodel import func
from .Crud import (
    create_hero, get_all_heroes, get_hero_by_id, update_hero, delete_hero,
    create_team, get_all_teams, update_team, delete_team,
    get_heroes_with_teams  # Add this
)

router = APIRouter(prefix="/heros", tags=["heros"])
SessionDep = Annotated[Session, Depends(get_session)]


@router.post("/")
def create(hero: schemas.HeroCreate, session: SessionDep):
    return create_hero(session, hero)


# Get all heroes
@router.get("/")
def get_all(session: SessionDep):
    return get_all_heroes(session)


# Get hero by ID
@router.get("/{hero_id}")
def get_by_id(hero_id: int, session: SessionDep):
    hero = get_hero_by_id(session, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero

@router.put("/{hero_id}")
def update_existing_hero(hero_id: int, hero: schemas.HeroUpdate, session: SessionDep):
    updated = update_hero(session, hero_id, hero.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Hero not found")
    return updated

@router.delete("/{hero_id}")
def delete_existing_hero(hero_id: int, session: SessionDep):
    deleted = delete_hero(session, hero_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Hero not found")
    return {"message": "Hero deleted successfully"}

@router.post("/teams/", tags=["teams"])
def create_new_team(team: Team, session: SessionDep):
    return create_team(session, team)

@router.get("/teams/", tags=["teams"])
def read_teams(session: SessionDep):
    return get_all_teams(session)

@router.put("/teams/{team_id}", tags=["teams"])
def update_existing_team(team_id: int, team: Team, session: SessionDep):
    return update_team(session, team_id, team.dict(exclude_unset=True))

@router.delete("/teams/{team_id}", tags=["teams"])
def delete_existing_team(team_id: int, session: SessionDep):
    return delete_team(session, team_id)

@router.get("/search/")
def search_heroes(session: SessionDep, name: str | None = None, min_age: int | None = None):
    statement = select(Hero)
    if name:
        statement = statement.where(Hero.name.contains(name))
    if min_age:
        statement = statement.where(Hero.age >= min_age)
    return session.exec(statement).all()

@router.get("/paginated/")
def get_heroes_paginated(session: SessionDep, skip: int = 0, limit: int = 10):
    statement = select(Hero).offset(skip).limit(limit)
    return session.exec(statement).all()

@router.get("/with-teams/")
def heroes_with_teams(session: SessionDep):
    return get_heroes_with_teams(session)

@router.get("/teams/{team_id}/heroes/", tags=["teams"])
def get_team_heroes(session: SessionDep, team_id: int):
    team = session.get(Team, team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return {"team": team.name, "heroes": team.heroes}

@router.post("/bulk/")
def create_multiple_heroes(session: SessionDep, heroes: list[schemas.HeroCreate]):
    db_heroes = [Hero.model_validate(hero) for hero in heroes]
    session.add_all(db_heroes)
    session.commit()
    return {"created": len(db_heroes)}

@router.get("/stats/team-count/", tags=["teams"])
def count_heroes_per_team(session: SessionDep):
    statement = select(Team.name, func.count(Hero.id)).join(Hero).group_by(Team.id)
    results = session.exec(statement).all()
    return [{"team": name, "hero_count": count} for name, count in results]


@router.patch("/{hero_id}")
def partial_update_hero(session: SessionDep, hero_id: int, hero: schemas.HeroUpdate):
    db_hero = session.get(Hero, hero_id)
    if not db_hero:
        raise HTTPException(status_code=404, detail="Hero not found")

    hero_data = hero.dict(exclude_unset=True)
    for key, value in hero_data.items():
        setattr(db_hero, key, value)

    session.commit()
    session.refresh(db_hero)
    return db_hero

@router.get("/stats/above-average-age/")
def heroes_above_avg_age(session: SessionDep):
    avg_age = session.exec(select(func.avg(Hero.age))).first()
    statement = select(Hero).where(Hero.age > avg_age)
    return session.exec(statement).all()

@router.delete("/teams/{team_id}/cascade/", tags=["teams"])
def delete_team_with_cascade(team_id: int, session: SessionDep):
    deleted = delete_team_cascade(session, team_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Team not found")
    return {"message": "Team deleted, heroes unassigned"}

@router.get("/sorted/")
def get_heroes_sorted(session: SessionDep, order_by: str = "name", desc: bool = False):
    column = getattr(Hero, order_by, Hero.name)
    statement = select(Hero).order_by(column.desc() if desc else column)
    return session.exec(statement).all()
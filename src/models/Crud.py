from sqlmodel import Session, select
from .models import Hero, Team
from .schemas import HeroCreate

# ✅ CORRECT
def create_hero(session: Session, hero: HeroCreate):
    db_hero = Hero.model_validate(hero)  # Use 'hero' parameter
    session.add(db_hero)
    session.commit()
    session.refresh(db_hero)  # Pass the hero object
    return db_hero

def get_all_heroes(session: Session):
    statement = select(Hero)
    heroes = session.exec(statement).all()
    return heroes

def get_hero_by_id(session: Session, hero_id: int):
    hero = session.get(Hero, hero_id)
    return hero

def update_hero(session: Session, hero_id: int, hero_data: dict):
    hero = session.get(Hero, hero_id)
    if not hero:
        return None
    for key, value in hero_data.items():
        setattr(hero, key, value)
    session.commit()
    session.refresh(hero)
    return hero

def delete_hero(session: Session, hero_id: int):
    hero = session.get(Hero, hero_id)
    if not hero:
        return None
    session.delete(hero)
    session.commit()
    return hero


# === TEAM CRUD (ADD THESE) ===
def create_team(session: Session, team: Team):
    session.add(team)
    session.commit()
    session.refresh(team)
    return team

def get_all_teams(session: Session):
    statement = select(Team)
    teams = session.exec(statement).all()
    return teams

def update_team(session: Session, team_id: int, team_data: dict):
    team = session.get(Team, team_id)
    if not team:
        return None
    for key, value in team_data.items():
        setattr(team, key, value)
    session.commit()
    session.refresh(team)
    return team

def delete_team(session: Session, team_id: int):
    team = session.get(Team, team_id)
    if not team:
        return None
    session.delete(team)
    session.commit()
    return team

def get_heroes_with_teams(session: Session):
    statement = select(Hero).where(Hero.team_id.isnot(None))
    heroes = session.exec(statement).all()
    return heroes

def delete_team_cascade(session: Session, team_id: int):
    team = session.get(Team, team_id)
    if not team:
        return None
    # Set team_id to null for all heroes in this team
    for hero in team.heroes:
        hero.team_id = None
    session.delete(team)
    session.commit()
    return team
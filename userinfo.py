from pydantic import BaseModel,Field
from typing import List,dict
from enum import Enum

class Goal(str,Enum):
    GainMuscle = "Gain muscle"
    LoseFat = "Lose body fat"
    Both = "Gain muscle and lose fat"

class MuscleGroups(str,Enum):
    # --- UPPER BODY ---
    # Chest
    CHEST = "chest"
    UPPER_CHEST = "upper chest"
    LOWER_CHEST = "lower chest"
    
    # Back
    BACK = "back"
    LATS = "lats"
    UPPER_BACK = "upper back"
    LOWER_BACK = "lower back"
    TRAPS = "traps"
    
    # Shoulders
    SHOULDERS = "shoulders"
    FRONT_DELTS = "front delts"
    SIDE_DELTS = "side delts"
    REAR_DELTS = "rear delts"
    
    # Arms
    BICEPS = "biceps"
    TRICEPS = "triceps"
    FOREARMS = "forearms"
    
    # --- LOWER BODY ---
    # Thighs & Hips
    QUADS = "quads"
    HAMSTRINGS = "hamstrings"
    GLUTES = "glutes"
    HIP_ADDUCTORS = "hip adductors"
    
    # Calves
    CALVES = "calves"
    GASTROC = "gastrocnemius"
    SOLEUS = "soleus"
    
    # --- CORE & TRUNK ---
    CORE = "core"
    ABS = "abs"
    OBLIQUES = "obliques"

class GoalDetails(BaseModel):
    Priority: List[MuscleGroups] = Field(...,min_length = 3, max_length =3)
    TargetFatLoss: str

class UserMetrics(BaseModel):
    height: float
    weight: float
    age: int
    goal: Goal

class Exercises(BaseModel):
    name: str
    sets: int
    rep_range: str
    notes: str

class DayPlan(BaseModel):
    day_name: str
    exercises:List[Exercises]

class FitnessPlan(BaseModel):
    split: str
    TargetCals: int
    TargetSteps: int
    WeeklySchedule: List[dict]
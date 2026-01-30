from pydantic import BaseModel
from typing import List, Optional
from enum import Enum


class Mood(str, Enum):
    HAPPY = "happy"
    SAD = "sad"
    ENERGETIC = "energetic"
    CALM = "calm"
    FOCUSED = "focused"
    ROMANTIC = "romantic"


class EnergyLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Track(BaseModel):
    id: str
    title: str
    artist: str
    album: str
    duration_seconds: int
    cover_url: str
    preview_url: Optional[str] = None


class Playlist(BaseModel):
    id: str
    name: str
    description: str
    mood: Mood
    energy_level: EnergyLevel
    tracks: List[Track]
    cover_url: str
    total_duration_seconds: int


class MoodRequest(BaseModel):
    mood: Mood
    energy_level: EnergyLevel = EnergyLevel.MEDIUM
    track_count: int = 10


class MoodResponse(BaseModel):
    playlist: Playlist
    mood_color: str
    mood_emoji: str

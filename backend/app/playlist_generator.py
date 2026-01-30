"""
Playlist generation logic for Moodify.
"""

import uuid
import random
from typing import List, Optional
from .models import Mood, EnergyLevel, Track, Playlist, MoodResponse
from .music_data import get_tracks_for_mood, MOOD_METADATA
from .jamendo_api import search_jamendo_tracks


def generate_playlist_name(mood: Mood, energy_level: EnergyLevel) -> str:
    """Generate a creative playlist name based on mood and energy."""
    name_templates = {
        Mood.HAPPY: {
            EnergyLevel.LOW: "Gentle Smiles",
            EnergyLevel.MEDIUM: "Sunshine Vibes",
            EnergyLevel.HIGH: "Pure Joy Explosion"
        },
        Mood.SAD: {
            EnergyLevel.LOW: "Quiet Reflections",
            EnergyLevel.MEDIUM: "Melancholy Moments",
            EnergyLevel.HIGH: "Emotional Storm"
        },
        Mood.ENERGETIC: {
            EnergyLevel.LOW: "Steady Momentum",
            EnergyLevel.MEDIUM: "Power Surge",
            EnergyLevel.HIGH: "Maximum Overdrive"
        },
        Mood.CALM: {
            EnergyLevel.LOW: "Deep Tranquility",
            EnergyLevel.MEDIUM: "Peaceful Waters",
            EnergyLevel.HIGH: "Serene Flow"
        },
        Mood.FOCUSED: {
            EnergyLevel.LOW: "Zen Focus",
            EnergyLevel.MEDIUM: "Deep Concentration",
            EnergyLevel.HIGH: "Laser Sharp"
        },
        Mood.ROMANTIC: {
            EnergyLevel.LOW: "Whispered Love",
            EnergyLevel.MEDIUM: "Heart Strings",
            EnergyLevel.HIGH: "Passionate Embrace"
        }
    }
    return name_templates.get(mood, {}).get(energy_level, "Moodify Mix")


def filter_by_energy(tracks: List[Track], energy_level: EnergyLevel) -> List[Track]:
    """
    Filter and reorder tracks based on energy level.
    In a real application, tracks would have energy metadata.
    Here we simulate by shuffling with a seed based on energy.
    """
    tracks_copy = tracks.copy()
    
    if energy_level == EnergyLevel.LOW:
        # Prefer slower, longer tracks
        tracks_copy.sort(key=lambda t: t.duration_seconds, reverse=True)
    elif energy_level == EnergyLevel.HIGH:
        # Prefer shorter, punchier tracks
        tracks_copy.sort(key=lambda t: t.duration_seconds)
    else:
        # Medium energy - shuffle for variety
        random.shuffle(tracks_copy)
    
    return tracks_copy


async def generate_playlist_with_jamendo(
    mood: Mood, 
    energy_level: EnergyLevel, 
    track_count: int = 10
) -> MoodResponse:
    """
    Generate a playlist using real music from Jamendo API.
    
    Args:
        mood: The target mood for the playlist
        energy_level: The desired energy level
        track_count: Number of tracks to include (default 10)
    
    Returns:
        MoodResponse containing the playlist and mood metadata
    """
    # Fetch real tracks from Jamendo
    tracks = await search_jamendo_tracks(
        mood=mood.value,
        limit=track_count,
        energy_level=energy_level.value
    )
    
    # If Jamendo returns no tracks, fall back to mock data
    if not tracks:
        return generate_playlist(mood, energy_level, track_count)
    
    # Calculate total duration
    total_duration = sum(track.duration_seconds for track in tracks)
    
    # Get mood metadata
    metadata = MOOD_METADATA.get(mood.value, {})
    
    # Create playlist
    playlist = Playlist(
        id=str(uuid.uuid4()),
        name=generate_playlist_name(mood, energy_level),
        description=metadata.get("description", f"A {mood.value} playlist for you"),
        mood=mood,
        energy_level=energy_level,
        tracks=tracks,
        cover_url=tracks[0].cover_url if tracks else f"https://picsum.photos/seed/{mood.value}{energy_level.value}/400/400",
        total_duration_seconds=total_duration
    )
    
    return MoodResponse(
        playlist=playlist,
        mood_color=metadata.get("gradient", metadata.get("color", "#6366F1")),
        mood_emoji=metadata.get("emoji", "🎵")
    )


def generate_playlist(mood: Mood, energy_level: EnergyLevel, track_count: int = 10) -> MoodResponse:
    """
    Generate a playlist based on mood and energy level.
    
    Args:
        mood: The target mood for the playlist
        energy_level: The desired energy level
        track_count: Number of tracks to include (default 10)
    
    Returns:
        MoodResponse containing the playlist and mood metadata
    """
    # Get tracks for the mood
    tracks = get_tracks_for_mood(mood.value, count=min(track_count, 12))
    
    # Filter by energy level
    tracks = filter_by_energy(tracks, energy_level)[:track_count]
    
    # Calculate total duration
    total_duration = sum(track.duration_seconds for track in tracks)
    
    # Get mood metadata
    metadata = MOOD_METADATA.get(mood.value, {})
    
    # Create playlist
    playlist = Playlist(
        id=str(uuid.uuid4()),
        name=generate_playlist_name(mood, energy_level),
        description=metadata.get("description", f"A {mood.value} playlist for you"),
        mood=mood,
        energy_level=energy_level,
        tracks=tracks,
        cover_url=f"https://picsum.photos/seed/{mood.value}{energy_level.value}/400/400",
        total_duration_seconds=total_duration
    )
    
    return MoodResponse(
        playlist=playlist,
        mood_color=metadata.get("gradient", metadata.get("color", "#6366F1")),
        mood_emoji=metadata.get("emoji", "🎵")
    )

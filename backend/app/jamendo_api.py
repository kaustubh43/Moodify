"""
Jamendo API Integration for Moodify.
Jamendo provides free, legal music streaming with Creative Commons licenses.
API Documentation: https://developer.jamendo.com/v3.0

To get your own API key (free):
1. Go to https://devportal.jamendo.com/
2. Create an account
3. Register a new application
4. Copy your Client ID and set it as JAMENDO_CLIENT_ID environment variable
"""

import os
import httpx
from typing import List, Optional
from .models import Track, Mood

# Jamendo API configuration
JAMENDO_API_BASE = "https://api.jamendo.com/v3.0"
# Get client ID from environment variable, fallback to provided ID
JAMENDO_CLIENT_ID = os.environ.get("JAMENDO_CLIENT_ID", "0e0bd7b0")

# Mood to Jamendo tags mapping
MOOD_TAG_MAPPING = {
    "happy": ["happy", "upbeat", "joyful", "fun", "positive", "cheerful"],
    "sad": ["sad", "melancholic", "emotional", "slow", "acoustic", "ballad"],
    "energetic": ["energetic", "powerful", "rock", "electronic", "dance", "workout"],
    "calm": ["calm", "relaxing", "ambient", "peaceful", "meditation", "sleep"],
    "focused": ["focus", "instrumental", "ambient", "study", "concentration", "lofi"],
    "romantic": ["romantic", "love", "sensual", "smooth", "jazz", "soul"],
}

# Mood to Jamendo speed/energy mapping
MOOD_SPEED_MAPPING = {
    "happy": {"speed": "medium+high", "acousticelectric": "electric"},
    "sad": {"speed": "low+medium", "acousticelectric": "acoustic"},
    "energetic": {"speed": "high+veryhigh", "acousticelectric": "electric"},
    "calm": {"speed": "verylow+low", "acousticelectric": "acoustic"},
    "focused": {"speed": "low+medium", "acousticelectric": "acoustic"},
    "romantic": {"speed": "low+medium", "acousticelectric": "acoustic"},
}


async def search_jamendo_tracks(
    mood: str,
    limit: int = 10,
    energy_level: str = "medium"
) -> List[Track]:
    """
    Search Jamendo for tracks matching the specified mood.
    
    Args:
        mood: The mood to search for
        limit: Maximum number of tracks to return
        energy_level: Energy level filter (low, medium, high)
    
    Returns:
        List of Track objects from Jamendo
    """
    tags = MOOD_TAG_MAPPING.get(mood, ["pop"])
    speed_config = MOOD_SPEED_MAPPING.get(mood, {})
    
    # Build query parameters
    params = {
        "client_id": JAMENDO_CLIENT_ID,
        "format": "json",
        "limit": limit,
        "include": "musicinfo",
        "groupby": "artist_id",  # Avoid too many songs from same artist
        "order": "popularity_week",  # Get popular tracks
        "tags": "+".join(tags[:3]),  # Use top 3 tags
        "imagesize": 300,
        "audioformat": "mp32",  # High quality MP3
    }
    
    # Add speed filter based on energy level
    if energy_level == "low":
        params["speed"] = "verylow+low"
    elif energy_level == "high":
        params["speed"] = "high+veryhigh"
    else:
        params["speed"] = speed_config.get("speed", "medium")
    
    # Add acoustic/electric filter based on mood
    if "acousticelectric" in speed_config:
        params["acousticelectric"] = speed_config["acousticelectric"]
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{JAMENDO_API_BASE}/tracks",
                params=params,
                timeout=10.0
            )
            response.raise_for_status()
            data = response.json()
            
            tracks = []
            for item in data.get("results", []):
                track = Track(
                    id=f"jamendo_{item['id']}",
                    title=item.get("name", "Unknown Title"),
                    artist=item.get("artist_name", "Unknown Artist"),
                    album=item.get("album_name", "Jamendo"),
                    duration_seconds=int(item.get("duration", 180)),
                    cover_url=item.get("album_image", item.get("image", "")),
                    preview_url=item.get("audio", None),  # Full track URL!
                )
                tracks.append(track)
            
            return tracks
            
    except httpx.HTTPError as e:
        print(f"Jamendo API error: {e}")
        return []
    except Exception as e:
        print(f"Error fetching from Jamendo: {e}")
        return []


async def get_track_details(track_id: str) -> Optional[Track]:
    """
    Get detailed information about a specific track.
    
    Args:
        track_id: The Jamendo track ID (without 'jamendo_' prefix)
    
    Returns:
        Track object or None if not found
    """
    # Remove prefix if present
    if track_id.startswith("jamendo_"):
        track_id = track_id[8:]
    
    params = {
        "client_id": JAMENDO_CLIENT_ID,
        "format": "json",
        "id": track_id,
        "include": "musicinfo+licenses",
        "imagesize": 300,
        "audioformat": "mp32",
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{JAMENDO_API_BASE}/tracks",
                params=params,
                timeout=10.0
            )
            response.raise_for_status()
            data = response.json()
            
            results = data.get("results", [])
            if not results:
                return None
            
            item = results[0]
            return Track(
                id=f"jamendo_{item['id']}",
                title=item.get("name", "Unknown Title"),
                artist=item.get("artist_name", "Unknown Artist"),
                album=item.get("album_name", "Jamendo"),
                duration_seconds=int(item.get("duration", 180)),
                cover_url=item.get("album_image", item.get("image", "")),
                preview_url=item.get("audio", None),
            )
            
    except Exception as e:
        print(f"Error fetching track details: {e}")
        return None


async def search_by_tags(tags: List[str], limit: int = 10) -> List[Track]:
    """
    Search Jamendo tracks by specific tags.
    
    Args:
        tags: List of tags to search for
        limit: Maximum number of tracks to return
    
    Returns:
        List of Track objects
    """
    params = {
        "client_id": JAMENDO_CLIENT_ID,
        "format": "json",
        "limit": limit,
        "tags": "+".join(tags),
        "imagesize": 300,
        "audioformat": "mp32",
        "order": "popularity_total",
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{JAMENDO_API_BASE}/tracks",
                params=params,
                timeout=10.0
            )
            response.raise_for_status()
            data = response.json()
            
            tracks = []
            for item in data.get("results", []):
                track = Track(
                    id=f"jamendo_{item['id']}",
                    title=item.get("name", "Unknown Title"),
                    artist=item.get("artist_name", "Unknown Artist"),
                    album=item.get("album_name", "Jamendo"),
                    duration_seconds=int(item.get("duration", 180)),
                    cover_url=item.get("album_image", item.get("image", "")),
                    preview_url=item.get("audio", None),
                )
                tracks.append(track)
            
            return tracks
            
    except Exception as e:
        print(f"Error searching by tags: {e}")
        return []

"""
Moodify API - Generate music playlists based on mood and energy level.
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional

from .models import Mood, EnergyLevel, MoodRequest, MoodResponse
from .playlist_generator import generate_playlist, generate_playlist_with_jamendo
from .music_data import MOOD_METADATA

app = FastAPI(
    title="Moodify API",
    description="Generate personalized music playlists based on your current mood and energy level",
    version="1.0.0"
)

# Configure CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "Moodify API",
        "version": "1.0.0",
        "description": "Generate music playlists that match your mood",
        "endpoints": {
            "moods": "/api/moods",
            "generate": "/api/generate",
            "health": "/api/health"
        }
    }


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "moodify-api"}


@app.get("/api/moods")
async def get_moods():
    """Get all available moods with their metadata."""
    moods = []
    for mood in Mood:
        metadata = MOOD_METADATA.get(mood.value, {})
        moods.append({
            "id": mood.value,
            "name": mood.value.capitalize(),
            "color": metadata.get("color", "#6366F1"),
            "gradient": metadata.get("gradient", ""),
            "emoji": metadata.get("emoji", "🎵"),
            "description": metadata.get("description", "")
        })
    return {"moods": moods}


@app.get("/api/energy-levels")
async def get_energy_levels():
    """Get all available energy levels."""
    return {
        "energy_levels": [
            {"id": "low", "name": "Low", "description": "Relaxed and mellow", "icon": "🔋"},
            {"id": "medium", "name": "Medium", "description": "Balanced and steady", "icon": "⚡"},
            {"id": "high", "name": "High", "description": "Intense and powerful", "icon": "🔥"}
        ]
    }


@app.post("/api/generate", response_model=MoodResponse)
async def generate_mood_playlist(
    request: MoodRequest,
    use_jamendo: Optional[bool] = Query(default=True, description="Use real music from Jamendo API")
):
    """
    Generate a playlist based on the specified mood and energy level.
    
    - **mood**: The target mood (happy, sad, energetic, calm, focused, romantic)
    - **energy_level**: The desired energy level (low, medium, high)
    - **track_count**: Number of tracks to include (default 10, max 12)
    - **use_jamendo**: If true, fetch real music from Jamendo (default: true)
    """
    try:
        # Validate track count
        track_count = min(max(request.track_count, 1), 12)
        
        # Generate the playlist
        if use_jamendo:
            response = await generate_playlist_with_jamendo(
                mood=request.mood,
                energy_level=request.energy_level,
                track_count=track_count
            )
        else:
            response = generate_playlist(
                mood=request.mood,
                energy_level=request.energy_level,
                track_count=track_count
            )
        
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating playlist: {str(e)}")


@app.get("/api/moods/{mood_id}")
async def get_mood_details(mood_id: str):
    """Get details for a specific mood."""
    try:
        mood = Mood(mood_id)
        metadata = MOOD_METADATA.get(mood.value, {})
        return {
            "id": mood.value,
            "name": mood.value.capitalize(),
            "color": metadata.get("color", "#6366F1"),
            "gradient": metadata.get("gradient", ""),
            "emoji": metadata.get("emoji", "🎵"),
            "description": metadata.get("description", "")
        }
    except ValueError:
        raise HTTPException(status_code=404, detail=f"Mood '{mood_id}' not found")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

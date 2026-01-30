# Moodify 🎵

Generate music playlists that match your current mood or energy level.

![Moodify](https://picsum.photos/seed/moodify-hero/800/400)

## Features

- **6 Mood Categories**: Happy, Sad, Energetic, Calm, Focused, Romantic
- **3 Energy Levels**: Low, Medium, High
- **Curated Playlists**: Get personalized playlists based on your selections
- **Beautiful UI**: Modern glass-morphism design with smooth animations
- **Responsive**: Works great on desktop and mobile devices

## Tech Stack

### Backend
- **Python 3.11+**
- **FastAPI** - Modern, fast web framework
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Lucide React** - Icons

## Project Structure

```
moodify/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py           # FastAPI application
│   │   ├── models.py         # Pydantic models
│   │   ├── music_data.py     # Mock music database
│   │   └── playlist_generator.py  # Playlist generation logic
│   └── requirements.txt
├── frontend/
│   ├── public/
│   │   └── moodify-icon.svg
│   ├── src/
│   │   ├── components/
│   │   │   ├── MoodCard.jsx
│   │   │   ├── EnergySelector.jsx
│   │   │   ├── Playlist.jsx
│   │   │   └── LoadingSpinner.jsx
│   │   ├── api.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
├── docker-compose.yml
├── Dockerfile.backend
├── Dockerfile.frontend
└── README.md
```

## Quick Start

### Option 1: Run with Docker (Recommended)

```bash
# Start both services
docker-compose up --build

# Access the app
# Frontend: http://localhost:5173
# API: http://localhost:8000
```

### Option 2: Run Locally

#### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload --port 8000
```

#### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Run the development server
npm run dev
```

The frontend will be available at `http://localhost:5173`
The API will be available at `http://localhost:8000`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/api/health` | Health check |
| GET | `/api/moods` | List all available moods |
| GET | `/api/moods/{mood_id}` | Get mood details |
| GET | `/api/energy-levels` | List energy levels |
| POST | `/api/generate` | Generate a playlist |

### Generate Playlist

**POST** `/api/generate`

Request body:
```json
{
  "mood": "happy",
  "energy_level": "medium",
  "track_count": 10
}
```

Response:
```json
{
  "playlist": {
    "id": "uuid",
    "name": "Sunshine Vibes",
    "description": "Upbeat and joyful tracks to brighten your day",
    "mood": "happy",
    "energy_level": "medium",
    "tracks": [...],
    "cover_url": "...",
    "total_duration_seconds": 2340
  },
  "mood_color": "linear-gradient(135deg, #FFD700 0%, #FFA500 100%)",
  "mood_emoji": "😊"
}
```

## Screenshots

### Mood Selection
Select from 6 different moods with beautiful animated cards.

### Energy Level
Fine-tune your playlist by selecting your desired energy level.

### Generated Playlist
View your personalized playlist with track details and durations.

## Future Improvements

- [ ] Spotify integration for real music playback
- [ ] User accounts and saved playlists
- [ ] More granular mood selections
- [ ] Music recommendations based on listening history
- [ ] Share playlists with friends
- [ ] Dark/Light theme toggle

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - feel free to use this project for your own purposes.

---

Made with ❤️ for music lovers

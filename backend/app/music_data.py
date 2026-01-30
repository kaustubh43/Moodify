"""
Mock music database for Moodify.
In production, this would integrate with Spotify, Apple Music, or similar APIs.
"""

from typing import List, Dict
from .models import Track, Mood

# Mock track database organized by mood
MUSIC_DATABASE: Dict[str, List[Dict]] = {
    "happy": [
        {"id": "h1", "title": "Happy", "artist": "Pharrell Williams", "album": "G I R L", "duration_seconds": 233, "cover_url": "https://picsum.photos/seed/happy1/300/300"},
        {"id": "h2", "title": "Walking on Sunshine", "artist": "Katrina and The Waves", "album": "Walking on Sunshine", "duration_seconds": 239, "cover_url": "https://picsum.photos/seed/happy2/300/300"},
        {"id": "h3", "title": "Good Vibrations", "artist": "The Beach Boys", "album": "Smiley Smile", "duration_seconds": 216, "cover_url": "https://picsum.photos/seed/happy3/300/300"},
        {"id": "h4", "title": "Don't Stop Me Now", "artist": "Queen", "album": "Jazz", "duration_seconds": 209, "cover_url": "https://picsum.photos/seed/happy4/300/300"},
        {"id": "h5", "title": "I Gotta Feeling", "artist": "The Black Eyed Peas", "album": "The E.N.D.", "duration_seconds": 289, "cover_url": "https://picsum.photos/seed/happy5/300/300"},
        {"id": "h6", "title": "Uptown Funk", "artist": "Mark Ronson ft. Bruno Mars", "album": "Uptown Special", "duration_seconds": 270, "cover_url": "https://picsum.photos/seed/happy6/300/300"},
        {"id": "h7", "title": "Can't Stop the Feeling", "artist": "Justin Timberlake", "album": "Trolls OST", "duration_seconds": 237, "cover_url": "https://picsum.photos/seed/happy7/300/300"},
        {"id": "h8", "title": "Best Day of My Life", "artist": "American Authors", "album": "Oh, What a Life", "duration_seconds": 194, "cover_url": "https://picsum.photos/seed/happy8/300/300"},
        {"id": "h9", "title": "Shake It Off", "artist": "Taylor Swift", "album": "1989", "duration_seconds": 219, "cover_url": "https://picsum.photos/seed/happy9/300/300"},
        {"id": "h10", "title": "Good as Hell", "artist": "Lizzo", "album": "Cuz I Love You", "duration_seconds": 194, "cover_url": "https://picsum.photos/seed/happy10/300/300"},
        {"id": "h11", "title": "Dancing Queen", "artist": "ABBA", "album": "Arrival", "duration_seconds": 231, "cover_url": "https://picsum.photos/seed/happy11/300/300"},
        {"id": "h12", "title": "September", "artist": "Earth, Wind & Fire", "album": "The Best of Earth, Wind & Fire", "duration_seconds": 215, "cover_url": "https://picsum.photos/seed/happy12/300/300"},
    ],
    "sad": [
        {"id": "s1", "title": "Someone Like You", "artist": "Adele", "album": "21", "duration_seconds": 285, "cover_url": "https://picsum.photos/seed/sad1/300/300"},
        {"id": "s2", "title": "Fix You", "artist": "Coldplay", "album": "X&Y", "duration_seconds": 294, "cover_url": "https://picsum.photos/seed/sad2/300/300"},
        {"id": "s3", "title": "Hurt", "artist": "Johnny Cash", "album": "American IV", "duration_seconds": 217, "cover_url": "https://picsum.photos/seed/sad3/300/300"},
        {"id": "s4", "title": "The Night We Met", "artist": "Lord Huron", "album": "Strange Trails", "duration_seconds": 205, "cover_url": "https://picsum.photos/seed/sad4/300/300"},
        {"id": "s5", "title": "Say Something", "artist": "A Great Big World", "album": "Is There Anybody Out There?", "duration_seconds": 229, "cover_url": "https://picsum.photos/seed/sad5/300/300"},
        {"id": "s6", "title": "Mad World", "artist": "Gary Jules", "album": "Trading Snakeoil for Wolftickets", "duration_seconds": 193, "cover_url": "https://picsum.photos/seed/sad6/300/300"},
        {"id": "s7", "title": "Everybody Hurts", "artist": "R.E.M.", "album": "Automatic for the People", "duration_seconds": 312, "cover_url": "https://picsum.photos/seed/sad7/300/300"},
        {"id": "s8", "title": "Skinny Love", "artist": "Bon Iver", "album": "For Emma, Forever Ago", "duration_seconds": 229, "cover_url": "https://picsum.photos/seed/sad8/300/300"},
        {"id": "s9", "title": "All I Want", "artist": "Kodaline", "album": "In a Perfect World", "duration_seconds": 305, "cover_url": "https://picsum.photos/seed/sad9/300/300"},
        {"id": "s10", "title": "Tears in Heaven", "artist": "Eric Clapton", "album": "Rush OST", "duration_seconds": 272, "cover_url": "https://picsum.photos/seed/sad10/300/300"},
        {"id": "s11", "title": "Hallelujah", "artist": "Jeff Buckley", "album": "Grace", "duration_seconds": 407, "cover_url": "https://picsum.photos/seed/sad11/300/300"},
        {"id": "s12", "title": "Let Her Go", "artist": "Passenger", "album": "All the Little Lights", "duration_seconds": 253, "cover_url": "https://picsum.photos/seed/sad12/300/300"},
    ],
    "energetic": [
        {"id": "e1", "title": "Eye of the Tiger", "artist": "Survivor", "album": "Eye of the Tiger", "duration_seconds": 245, "cover_url": "https://picsum.photos/seed/energy1/300/300"},
        {"id": "e2", "title": "Stronger", "artist": "Kanye West", "album": "Graduation", "duration_seconds": 312, "cover_url": "https://picsum.photos/seed/energy2/300/300"},
        {"id": "e3", "title": "Thunderstruck", "artist": "AC/DC", "album": "The Razors Edge", "duration_seconds": 292, "cover_url": "https://picsum.photos/seed/energy3/300/300"},
        {"id": "e4", "title": "Lose Yourself", "artist": "Eminem", "album": "8 Mile OST", "duration_seconds": 326, "cover_url": "https://picsum.photos/seed/energy4/300/300"},
        {"id": "e5", "title": "Till I Collapse", "artist": "Eminem", "album": "The Eminem Show", "duration_seconds": 298, "cover_url": "https://picsum.photos/seed/energy5/300/300"},
        {"id": "e6", "title": "Can't Hold Us", "artist": "Macklemore & Ryan Lewis", "album": "The Heist", "duration_seconds": 258, "cover_url": "https://picsum.photos/seed/energy6/300/300"},
        {"id": "e7", "title": "Pump It", "artist": "The Black Eyed Peas", "album": "Monkey Business", "duration_seconds": 213, "cover_url": "https://picsum.photos/seed/energy7/300/300"},
        {"id": "e8", "title": "Titanium", "artist": "David Guetta ft. Sia", "album": "Nothing but the Beat", "duration_seconds": 245, "cover_url": "https://picsum.photos/seed/energy8/300/300"},
        {"id": "e9", "title": "Levels", "artist": "Avicii", "album": "True", "duration_seconds": 207, "cover_url": "https://picsum.photos/seed/energy9/300/300"},
        {"id": "e10", "title": "Run the World (Girls)", "artist": "Beyoncé", "album": "4", "duration_seconds": 236, "cover_url": "https://picsum.photos/seed/energy10/300/300"},
        {"id": "e11", "title": "Power", "artist": "Kanye West", "album": "My Beautiful Dark Twisted Fantasy", "duration_seconds": 292, "cover_url": "https://picsum.photos/seed/energy11/300/300"},
        {"id": "e12", "title": "Believer", "artist": "Imagine Dragons", "album": "Evolve", "duration_seconds": 204, "cover_url": "https://picsum.photos/seed/energy12/300/300"},
    ],
    "calm": [
        {"id": "c1", "title": "Weightless", "artist": "Marconi Union", "album": "Weightless", "duration_seconds": 480, "cover_url": "https://picsum.photos/seed/calm1/300/300"},
        {"id": "c2", "title": "Claire de Lune", "artist": "Claude Debussy", "album": "Suite bergamasque", "duration_seconds": 300, "cover_url": "https://picsum.photos/seed/calm2/300/300"},
        {"id": "c3", "title": "Gymnopédie No. 1", "artist": "Erik Satie", "album": "Gymnopédies", "duration_seconds": 195, "cover_url": "https://picsum.photos/seed/calm3/300/300"},
        {"id": "c4", "title": "The Sound of Silence", "artist": "Simon & Garfunkel", "album": "Wednesday Morning, 3 A.M.", "duration_seconds": 187, "cover_url": "https://picsum.photos/seed/calm4/300/300"},
        {"id": "c5", "title": "Breathe", "artist": "Pink Floyd", "album": "The Dark Side of the Moon", "duration_seconds": 169, "cover_url": "https://picsum.photos/seed/calm5/300/300"},
        {"id": "c6", "title": "River Flows in You", "artist": "Yiruma", "album": "First Love", "duration_seconds": 203, "cover_url": "https://picsum.photos/seed/calm6/300/300"},
        {"id": "c7", "title": "Ocean Eyes", "artist": "Billie Eilish", "album": "Don't Smile at Me", "duration_seconds": 200, "cover_url": "https://picsum.photos/seed/calm7/300/300"},
        {"id": "c8", "title": "Bloom", "artist": "The Paper Kites", "album": "Woodland", "duration_seconds": 227, "cover_url": "https://picsum.photos/seed/calm8/300/300"},
        {"id": "c9", "title": "Sunset Lover", "artist": "Petit Biscuit", "album": "Presence", "duration_seconds": 221, "cover_url": "https://picsum.photos/seed/calm9/300/300"},
        {"id": "c10", "title": "Moon River", "artist": "Audrey Hepburn", "album": "Breakfast at Tiffany's OST", "duration_seconds": 171, "cover_url": "https://picsum.photos/seed/calm10/300/300"},
        {"id": "c11", "title": "Experience", "artist": "Ludovico Einaudi", "album": "In a Time Lapse", "duration_seconds": 309, "cover_url": "https://picsum.photos/seed/calm11/300/300"},
        {"id": "c12", "title": "Intro", "artist": "The xx", "album": "xx", "duration_seconds": 127, "cover_url": "https://picsum.photos/seed/calm12/300/300"},
    ],
    "focused": [
        {"id": "f1", "title": "Time", "artist": "Hans Zimmer", "album": "Inception OST", "duration_seconds": 275, "cover_url": "https://picsum.photos/seed/focus1/300/300"},
        {"id": "f2", "title": "Interstellar Main Theme", "artist": "Hans Zimmer", "album": "Interstellar OST", "duration_seconds": 282, "cover_url": "https://picsum.photos/seed/focus2/300/300"},
        {"id": "f3", "title": "Brain Power", "artist": "NOMA", "album": "Brain Power", "duration_seconds": 327, "cover_url": "https://picsum.photos/seed/focus3/300/300"},
        {"id": "f4", "title": "Deep Focus", "artist": "Concentration Music", "album": "Study Music", "duration_seconds": 420, "cover_url": "https://picsum.photos/seed/focus4/300/300"},
        {"id": "f5", "title": "Strobe", "artist": "deadmau5", "album": "For Lack of a Better Name", "duration_seconds": 637, "cover_url": "https://picsum.photos/seed/focus5/300/300"},
        {"id": "f6", "title": "Resonance", "artist": "HOME", "album": "Odyssey", "duration_seconds": 213, "cover_url": "https://picsum.photos/seed/focus6/300/300"},
        {"id": "f7", "title": "Intro", "artist": "C418", "album": "Minecraft - Volume Alpha", "duration_seconds": 97, "cover_url": "https://picsum.photos/seed/focus7/300/300"},
        {"id": "f8", "title": "Sweden", "artist": "C418", "album": "Minecraft - Volume Alpha", "duration_seconds": 215, "cover_url": "https://picsum.photos/seed/focus8/300/300"},
        {"id": "f9", "title": "Opus", "artist": "Eric Prydz", "album": "Opus", "duration_seconds": 540, "cover_url": "https://picsum.photos/seed/focus9/300/300"},
        {"id": "f10", "title": "We're Finally Landing", "artist": "HOME", "album": "Odyssey", "duration_seconds": 257, "cover_url": "https://picsum.photos/seed/focus10/300/300"},
        {"id": "f11", "title": "Divenire", "artist": "Ludovico Einaudi", "album": "Divenire", "duration_seconds": 410, "cover_url": "https://picsum.photos/seed/focus11/300/300"},
        {"id": "f12", "title": "First Step", "artist": "Hans Zimmer", "album": "Interstellar OST", "duration_seconds": 260, "cover_url": "https://picsum.photos/seed/focus12/300/300"},
    ],
    "romantic": [
        {"id": "r1", "title": "Perfect", "artist": "Ed Sheeran", "album": "÷", "duration_seconds": 263, "cover_url": "https://picsum.photos/seed/romantic1/300/300"},
        {"id": "r2", "title": "All of Me", "artist": "John Legend", "album": "Love in the Future", "duration_seconds": 269, "cover_url": "https://picsum.photos/seed/romantic2/300/300"},
        {"id": "r3", "title": "Thinking Out Loud", "artist": "Ed Sheeran", "album": "x", "duration_seconds": 281, "cover_url": "https://picsum.photos/seed/romantic3/300/300"},
        {"id": "r4", "title": "At Last", "artist": "Etta James", "album": "At Last!", "duration_seconds": 181, "cover_url": "https://picsum.photos/seed/romantic4/300/300"},
        {"id": "r5", "title": "Can't Help Falling in Love", "artist": "Elvis Presley", "album": "Blue Hawaii", "duration_seconds": 180, "cover_url": "https://picsum.photos/seed/romantic5/300/300"},
        {"id": "r6", "title": "La Vie En Rose", "artist": "Edith Piaf", "album": "La Vie En Rose", "duration_seconds": 197, "cover_url": "https://picsum.photos/seed/romantic6/300/300"},
        {"id": "r7", "title": "Make You Feel My Love", "artist": "Adele", "album": "19", "duration_seconds": 213, "cover_url": "https://picsum.photos/seed/romantic7/300/300"},
        {"id": "r8", "title": "I Will Always Love You", "artist": "Whitney Houston", "album": "The Bodyguard OST", "duration_seconds": 273, "cover_url": "https://picsum.photos/seed/romantic8/300/300"},
        {"id": "r9", "title": "Endless Love", "artist": "Diana Ross & Lionel Richie", "album": "Endless Love", "duration_seconds": 267, "cover_url": "https://picsum.photos/seed/romantic9/300/300"},
        {"id": "r10", "title": "A Thousand Years", "artist": "Christina Perri", "album": "The Twilight Saga: Breaking Dawn", "duration_seconds": 285, "cover_url": "https://picsum.photos/seed/romantic10/300/300"},
        {"id": "r11", "title": "Unchained Melody", "artist": "The Righteous Brothers", "album": "Ghost OST", "duration_seconds": 218, "cover_url": "https://picsum.photos/seed/romantic11/300/300"},
        {"id": "r12", "title": "Your Song", "artist": "Elton John", "album": "Elton John", "duration_seconds": 242, "cover_url": "https://picsum.photos/seed/romantic12/300/300"},
    ],
}


def get_tracks_for_mood(mood: str, count: int = 10) -> List[Track]:
    """Get tracks matching the specified mood."""
    mood_tracks = MUSIC_DATABASE.get(mood, [])
    selected = mood_tracks[:count]
    return [Track(**track) for track in selected]


MOOD_METADATA = {
    "happy": {
        "color": "#FFD700",
        "gradient": "linear-gradient(135deg, #FFD700 0%, #FFA500 100%)",
        "emoji": "😊",
        "description": "Upbeat and joyful tracks to brighten your day"
    },
    "sad": {
        "color": "#6B7B8C",
        "gradient": "linear-gradient(135deg, #6B7B8C 0%, #4A5568 100%)",
        "emoji": "😢",
        "description": "Melancholic melodies for reflective moments"
    },
    "energetic": {
        "color": "#FF4500",
        "gradient": "linear-gradient(135deg, #FF4500 0%, #FF6B35 100%)",
        "emoji": "⚡",
        "description": "High-energy beats to power your workout"
    },
    "calm": {
        "color": "#87CEEB",
        "gradient": "linear-gradient(135deg, #87CEEB 0%, #98D8C8 100%)",
        "emoji": "🧘",
        "description": "Peaceful sounds for relaxation and meditation"
    },
    "focused": {
        "color": "#9370DB",
        "gradient": "linear-gradient(135deg, #9370DB 0%, #7B68EE 100%)",
        "emoji": "🎯",
        "description": "Ambient tracks to enhance concentration"
    },
    "romantic": {
        "color": "#FF69B4",
        "gradient": "linear-gradient(135deg, #FF69B4 0%, #FF1493 100%)",
        "emoji": "💕",
        "description": "Love songs for intimate moments"
    },
}

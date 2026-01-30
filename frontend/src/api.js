const API_BASE_URL = '/api';

export async function fetchMoods() {
  const response = await fetch(`${API_BASE_URL}/moods`);
  if (!response.ok) {
    throw new Error('Failed to fetch moods');
  }
  return response.json();
}

export async function fetchEnergyLevels() {
  const response = await fetch(`${API_BASE_URL}/energy-levels`);
  if (!response.ok) {
    throw new Error('Failed to fetch energy levels');
  }
  return response.json();
}

export async function generatePlaylist(mood, energyLevel, trackCount = 10) {
  const response = await fetch(`${API_BASE_URL}/generate`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      mood,
      energy_level: energyLevel,
      track_count: trackCount,
    }),
  });
  
  if (!response.ok) {
    throw new Error('Failed to generate playlist');
  }
  
  return response.json();
}

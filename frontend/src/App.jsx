import React, { useState, useEffect } from 'react';
import { Music, Sparkles, ChevronRight } from 'lucide-react';
import { MoodCard } from './components/MoodCard';
import { EnergySelector } from './components/EnergySelector';
import { Playlist } from './components/Playlist';
import { LoadingSpinner } from './components/LoadingSpinner';
import { AudioPlayer } from './components/AudioPlayer';
import { fetchMoods, fetchEnergyLevels, generatePlaylist } from './api';

function App() {
  const [moods, setMoods] = useState([]);
  const [energyLevels, setEnergyLevels] = useState([]);
  const [selectedMood, setSelectedMood] = useState(null);
  const [selectedEnergy, setSelectedEnergy] = useState('medium');
  const [playlist, setPlaylist] = useState(null);
  const [moodColor, setMoodColor] = useState('');
  const [moodEmoji, setMoodEmoji] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [step, setStep] = useState(1); // 1: mood, 2: energy, 3: playlist
  const [currentTrackIndex, setCurrentTrackIndex] = useState(0);
  const [isPlaying, setIsPlaying] = useState(false);

  useEffect(() => {
    async function loadData() {
      try {
        const [moodsData, energyData] = await Promise.all([
          fetchMoods(),
          fetchEnergyLevels()
        ]);
        setMoods(moodsData.moods);
        setEnergyLevels(energyData.energy_levels);
      } catch (err) {
        setError('Failed to load data. Make sure the backend is running.');
        console.error(err);
      }
    }
    loadData();
  }, []);

  const handleMoodSelect = (mood) => {
    setSelectedMood(mood);
    setStep(2);
  };

  const handleGenerate = async () => {
    if (!selectedMood) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const result = await generatePlaylist(selectedMood.id, selectedEnergy);
      setPlaylist(result.playlist);
      setMoodColor(result.mood_color);
      setMoodEmoji(result.mood_emoji);
      setStep(3);
    } catch (err) {
      setError('Failed to generate playlist. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleBack = () => {
    setPlaylist(null);
    setSelectedMood(null);
    setStep(1);
    setCurrentTrackIndex(0);
    setIsPlaying(false);
  };

  const handleBackToMood = () => {
    setStep(1);
  };

  const handlePlayTrack = (index) => {
    setCurrentTrackIndex(index);
    setIsPlaying(true);
  };

  const handleTrackChange = (index) => {
    setCurrentTrackIndex(index);
  };

  return (
    <div className="min-h-screen">
      {/* Background decorations */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-1/4 -left-20 w-96 h-96 bg-indigo-500/20 rounded-full blur-3xl" />
        <div className="absolute bottom-1/4 -right-20 w-96 h-96 bg-purple-500/20 rounded-full blur-3xl" />
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-pink-500/10 rounded-full blur-3xl" />
      </div>

      <div className="relative z-10 container mx-auto px-4 py-8 max-w-6xl">
        {/* Header */}
        <header className="text-center mb-12">
          <div className="flex items-center justify-center gap-3 mb-4">
            <div className="p-3 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-2xl shadow-lg shadow-indigo-500/30">
              <Music className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-4xl md:text-5xl font-bold bg-gradient-to-r from-white via-purple-200 to-pink-200 bg-clip-text text-transparent">
              Moodify
            </h1>
          </div>
          <p className="text-lg text-white/60 max-w-md mx-auto">
            Generate the perfect playlist that matches your current mood and energy
          </p>
        </header>

        {/* Error Message */}
        {error && (
          <div className="mb-8 p-4 bg-red-500/20 border border-red-500/30 rounded-xl text-center text-red-200">
            {error}
          </div>
        )}

        {/* Loading State */}
        {loading && <LoadingSpinner />}

        {/* Step Indicator */}
        {!loading && !playlist && (
          <div className="flex items-center justify-center gap-4 mb-8">
            <div className={`flex items-center gap-2 px-4 py-2 rounded-full ${step >= 1 ? 'bg-white/20 text-white' : 'text-white/40'}`}>
              <span className="w-6 h-6 rounded-full bg-white/20 flex items-center justify-center text-sm font-bold">1</span>
              <span className="hidden sm:inline">Choose Mood</span>
            </div>
            <ChevronRight className="text-white/30" size={20} />
            <div className={`flex items-center gap-2 px-4 py-2 rounded-full ${step >= 2 ? 'bg-white/20 text-white' : 'text-white/40'}`}>
              <span className="w-6 h-6 rounded-full bg-white/20 flex items-center justify-center text-sm font-bold">2</span>
              <span className="hidden sm:inline">Set Energy</span>
            </div>
          </div>
        )}

        {/* Main Content */}
        {!loading && !playlist && (
          <>
            {/* Step 1: Mood Selection */}
            {step >= 1 && (
              <section className={`mb-12 transition-opacity duration-300 ${step === 1 ? 'opacity-100' : 'opacity-60'}`}>
                <h2 className="text-2xl font-semibold text-white mb-6 text-center flex items-center justify-center gap-2">
                  <Sparkles className="text-yellow-400" size={24} />
                  How are you feeling?
                </h2>
                <div className="grid grid-cols-2 md:grid-cols-3 gap-4 md:gap-6">
                  {moods.map((mood) => (
                    <MoodCard
                      key={mood.id}
                      mood={mood}
                      isSelected={selectedMood?.id === mood.id}
                      onClick={() => handleMoodSelect(mood)}
                    />
                  ))}
                </div>
              </section>
            )}

            {/* Step 2: Energy Level */}
            {step >= 2 && selectedMood && (
              <section className="mb-12 animate-fade-in-up">
                <div className="flex items-center justify-between mb-6">
                  <button 
                    onClick={handleBackToMood}
                    className="text-white/60 hover:text-white transition-colors flex items-center gap-1"
                  >
                    ← Back
                  </button>
                  <h2 className="text-2xl font-semibold text-white text-center">
                    Select your energy level
                  </h2>
                  <div className="w-16" /> {/* Spacer for centering */}
                </div>
                
                <div className="mb-8">
                  <EnergySelector
                    levels={energyLevels}
                    selectedLevel={selectedEnergy}
                    onSelect={setSelectedEnergy}
                  />
                </div>

                <div className="text-center">
                  <button
                    onClick={handleGenerate}
                    disabled={!selectedMood}
                    className="btn-primary text-lg px-10 py-4 disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    <span className="flex items-center gap-2">
                      <Sparkles size={20} />
                      Generate Playlist
                    </span>
                  </button>
                </div>
              </section>
            )}
          </>
        )}

        {/* Playlist Display */}
        {!loading && playlist && (
          <Playlist 
            playlist={playlist} 
            moodColor={moodColor}
            moodEmoji={moodEmoji}
            onBack={handleBack}
            onPlayTrack={handlePlayTrack}
            currentTrackIndex={currentTrackIndex}
            isPlaying={isPlaying}
          />
        )}

        {/* Audio Player */}
        {playlist && playlist.tracks.length > 0 && (
          <AudioPlayer 
            tracks={playlist.tracks}
            currentTrackIndex={currentTrackIndex}
            onTrackChange={handleTrackChange}
          />
        )}

        {/* Footer */}
        <footer className="mt-16 text-center text-white/30 text-sm">
          <p>Made with ❤️ for music lovers</p>
          <p className="mt-1">© 2026 Moodify</p>
        </footer>
      </div>
    </div>
  );
}

export default App;

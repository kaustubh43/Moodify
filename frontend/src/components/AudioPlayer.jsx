import React, { useState, useRef, useEffect } from 'react';
import { Play, Pause, SkipBack, SkipForward, Volume2, VolumeX } from 'lucide-react';

function formatTime(seconds) {
  if (isNaN(seconds)) return '0:00';
  const mins = Math.floor(seconds / 60);
  const secs = Math.floor(seconds % 60);
  return `${mins}:${secs.toString().padStart(2, '0')}`;
}

export function AudioPlayer({ tracks, currentTrackIndex, onTrackChange }) {
  const audioRef = useRef(null);
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [volume, setVolume] = useState(0.7);
  const [isMuted, setIsMuted] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  const currentTrack = tracks[currentTrackIndex];

  useEffect(() => {
    if (audioRef.current) {
      audioRef.current.volume = isMuted ? 0 : volume;
    }
  }, [volume, isMuted]);

  useEffect(() => {
    // Reset player state when track changes
    setCurrentTime(0);
    setIsPlaying(false);
    setIsLoading(true);
  }, [currentTrackIndex]);

  const handlePlay = () => {
    if (audioRef.current) {
      if (isPlaying) {
        audioRef.current.pause();
      } else {
        audioRef.current.play().catch(console.error);
      }
      setIsPlaying(!isPlaying);
    }
  };

  const handlePrevious = () => {
    const newIndex = currentTrackIndex > 0 ? currentTrackIndex - 1 : tracks.length - 1;
    onTrackChange(newIndex);
  };

  const handleNext = () => {
    const newIndex = currentTrackIndex < tracks.length - 1 ? currentTrackIndex + 1 : 0;
    onTrackChange(newIndex);
  };

  const handleTimeUpdate = () => {
    if (audioRef.current) {
      setCurrentTime(audioRef.current.currentTime);
    }
  };

  const handleLoadedMetadata = () => {
    if (audioRef.current) {
      setDuration(audioRef.current.duration);
      setIsLoading(false);
    }
  };

  const handleSeek = (e) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const percent = (e.clientX - rect.left) / rect.width;
    if (audioRef.current && duration) {
      audioRef.current.currentTime = percent * duration;
      setCurrentTime(percent * duration);
    }
  };

  const handleVolumeChange = (e) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const percent = (e.clientX - rect.left) / rect.width;
    setVolume(Math.max(0, Math.min(1, percent)));
    setIsMuted(false);
  };

  const handleEnded = () => {
    handleNext();
    // Auto-play next track
    setTimeout(() => {
      if (audioRef.current) {
        audioRef.current.play().catch(console.error);
        setIsPlaying(true);
      }
    }, 100);
  };

  const toggleMute = () => {
    setIsMuted(!isMuted);
  };

  if (!currentTrack) return null;

  const hasAudio = currentTrack.preview_url;
  const progress = duration ? (currentTime / duration) * 100 : 0;

  return (
    <div className="fixed bottom-0 left-0 right-0 z-50">
      <div className="glass-strong border-t border-white/10 px-4 py-3">
        <div className="container mx-auto max-w-6xl flex items-center gap-4">
          {/* Track Info */}
          <div className="flex items-center gap-3 min-w-0 flex-1 md:flex-initial md:w-64">
            <img 
              src={currentTrack.cover_url} 
              alt={currentTrack.album}
              className="w-12 h-12 rounded-lg object-cover flex-shrink-0"
            />
            <div className="min-w-0">
              <div className="font-medium text-white text-sm truncate">
                {currentTrack.title}
              </div>
              <div className="text-xs text-white/60 truncate">
                {currentTrack.artist}
              </div>
            </div>
          </div>

          {/* Player Controls */}
          <div className="flex-1 flex flex-col items-center gap-2">
            <div className="flex items-center gap-4">
              <button 
                onClick={handlePrevious}
                className="text-white/70 hover:text-white transition-colors"
              >
                <SkipBack size={20} />
              </button>
              
              <button 
                onClick={handlePlay}
                disabled={!hasAudio || isLoading}
                className={`w-10 h-10 rounded-full flex items-center justify-center transition-all
                  ${hasAudio 
                    ? 'bg-white text-gray-900 hover:scale-105' 
                    : 'bg-white/20 text-white/40 cursor-not-allowed'
                  }`}
                title={hasAudio ? (isPlaying ? 'Pause' : 'Play') : 'No audio available'}
              >
                {isLoading ? (
                  <div className="w-4 h-4 border-2 border-gray-900/30 border-t-gray-900 rounded-full animate-spin" />
                ) : isPlaying ? (
                  <Pause size={18} fill="currentColor" />
                ) : (
                  <Play size={18} fill="currentColor" className="ml-0.5" />
                )}
              </button>
              
              <button 
                onClick={handleNext}
                className="text-white/70 hover:text-white transition-colors"
              >
                <SkipForward size={20} />
              </button>
            </div>

            {/* Progress Bar */}
            <div className="w-full max-w-md flex items-center gap-2">
              <span className="text-xs text-white/50 w-10 text-right">
                {formatTime(currentTime)}
              </span>
              <div 
                className="flex-1 h-1 bg-white/20 rounded-full cursor-pointer group"
                onClick={handleSeek}
              >
                <div 
                  className="h-full bg-white rounded-full relative group-hover:bg-indigo-400 transition-colors"
                  style={{ width: `${progress}%` }}
                >
                  <div className="absolute right-0 top-1/2 -translate-y-1/2 w-3 h-3 bg-white rounded-full opacity-0 group-hover:opacity-100 transition-opacity" />
                </div>
              </div>
              <span className="text-xs text-white/50 w-10">
                {formatTime(duration)}
              </span>
            </div>
          </div>

          {/* Volume Control */}
          <div className="hidden md:flex items-center gap-2 w-32">
            <button onClick={toggleMute} className="text-white/70 hover:text-white transition-colors">
              {isMuted || volume === 0 ? <VolumeX size={18} /> : <Volume2 size={18} />}
            </button>
            <div 
              className="flex-1 h-1 bg-white/20 rounded-full cursor-pointer group"
              onClick={handleVolumeChange}
            >
              <div 
                className="h-full bg-white/60 rounded-full group-hover:bg-white transition-colors"
                style={{ width: `${isMuted ? 0 : volume * 100}%` }}
              />
            </div>
          </div>

          {/* Audio Element */}
          {hasAudio && (
            <audio
              ref={audioRef}
              src={currentTrack.preview_url}
              onTimeUpdate={handleTimeUpdate}
              onLoadedMetadata={handleLoadedMetadata}
              onEnded={handleEnded}
              onPlay={() => setIsPlaying(true)}
              onPause={() => setIsPlaying(false)}
              onCanPlay={() => setIsLoading(false)}
              onWaiting={() => setIsLoading(true)}
            />
          )}
        </div>

        {/* No Audio Warning */}
        {!hasAudio && (
          <div className="text-center text-xs text-yellow-400/70 mt-1">
            ⚠️ No audio stream available for this track
          </div>
        )}
      </div>
    </div>
  );
}

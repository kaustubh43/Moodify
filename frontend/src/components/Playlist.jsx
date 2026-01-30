import React from 'react';
import { Play, Pause, Clock, Music2, Headphones } from 'lucide-react';

function formatDuration(seconds) {
  const mins = Math.floor(seconds / 60);
  const secs = seconds % 60;
  return `${mins}:${secs.toString().padStart(2, '0')}`;
}

function formatTotalDuration(seconds) {
  const hours = Math.floor(seconds / 3600);
  const mins = Math.floor((seconds % 3600) / 60);
  if (hours > 0) {
    return `${hours}h ${mins}m`;
  }
  return `${mins} min`;
}

export function Playlist({ playlist, moodColor, moodEmoji, onBack, onPlayTrack, currentTrackIndex, isPlaying }) {
  const hasRealMusic = playlist.tracks.some(t => t.preview_url);
  
  return (
    <div className="animate-fade-in-up pb-28">
      {/* Playlist Header */}
      <div 
        className="relative rounded-3xl p-8 mb-8 overflow-hidden"
        style={{ background: moodColor }}
      >
        {/* Background pattern */}
        <div className="absolute inset-0 opacity-10">
          <div className="absolute top-10 left-10 text-8xl">{moodEmoji}</div>
          <div className="absolute bottom-10 right-10 text-8xl transform rotate-12">{moodEmoji}</div>
        </div>
        
        <div className="relative z-10 flex flex-col md:flex-row gap-6 items-center md:items-end">
          {/* Playlist Cover */}
          <div className="w-48 h-48 rounded-2xl shadow-2xl overflow-hidden flex-shrink-0">
            <img 
              src={playlist.cover_url} 
              alt={playlist.name}
              className="w-full h-full object-cover"
            />
          </div>
          
          {/* Playlist Info */}
          <div className="text-center md:text-left">
            <span className="text-sm font-medium uppercase tracking-wider text-white/80 flex items-center gap-2 justify-center md:justify-start">
              <Music2 size={14} />
              {hasRealMusic ? 'Live Playlist' : 'Playlist'}
              {hasRealMusic && <Headphones size={14} className="text-green-300" />}
            </span>
            <h1 className="text-4xl md:text-5xl font-bold text-white mt-2 mb-4 drop-shadow-lg">
              {playlist.name}
            </h1>
            <p className="text-white/80 mb-4 max-w-md">
              {playlist.description}
            </p>
            <div className="flex items-center gap-4 text-sm text-white/70 justify-center md:justify-start">
              <span className="flex items-center gap-1">
                <Clock size={14} />
                {formatTotalDuration(playlist.total_duration_seconds)}
              </span>
              <span>•</span>
              <span>{playlist.tracks.length} tracks</span>
              {hasRealMusic && (
                <>
                  <span>•</span>
                  <span className="text-green-300 flex items-center gap-1">
                    <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
                    Powered by Jamendo
                  </span>
                </>
              )}
            </div>
          </div>
        </div>
      </div>
      
      {/* Action Buttons */}
      <div className="flex gap-4 mb-8">
        <button 
          onClick={() => onPlayTrack(0)} 
          className="btn-primary flex items-center gap-2"
        >
          <Play size={20} fill="currentColor" />
          Play All
        </button>
        <button onClick={onBack} className="btn-secondary">
          Generate New
        </button>
      </div>
      
      {/* Track List */}
      <div className="glass rounded-2xl overflow-hidden">
        <div className="px-6 py-4 border-b border-white/10">
          <div className="grid grid-cols-12 gap-4 text-xs font-medium text-white/50 uppercase tracking-wider">
            <div className="col-span-1">#</div>
            <div className="col-span-6">Title</div>
            <div className="col-span-4 hidden sm:block">Album</div>
            <div className="col-span-1 text-right">
              <Clock size={14} className="inline" />
            </div>
          </div>
        </div>
        
        <div className="divide-y divide-white/5">
          {playlist.tracks.map((track, index) => {
            const isCurrentTrack = currentTrackIndex === index;
            const isThisPlaying = isCurrentTrack && isPlaying;
            
            return (
              <div 
                key={track.id}
                onClick={() => onPlayTrack(index)}
                className={`track-item px-6 py-4 grid grid-cols-12 gap-4 items-center group cursor-pointer
                  ${isCurrentTrack ? 'bg-white/10' : ''}`}
              >
                {/* Track Number / Play Button */}
                <div className="col-span-1 text-white/50 group-hover:text-white">
                  {isThisPlaying ? (
                    <div className="flex items-center gap-0.5">
                      <span className="w-1 h-3 bg-green-400 rounded-full animate-pulse" />
                      <span className="w-1 h-4 bg-green-400 rounded-full animate-pulse delay-75" />
                      <span className="w-1 h-2 bg-green-400 rounded-full animate-pulse delay-150" />
                    </div>
                  ) : isCurrentTrack ? (
                    <Pause size={16} className="text-green-400" />
                  ) : (
                    <>
                      <span className="group-hover:hidden">{index + 1}</span>
                      <Play size={16} className="hidden group-hover:block" fill="currentColor" />
                    </>
                  )}
                </div>
                
                {/* Track Info */}
                <div className="col-span-6 flex items-center gap-3">
                  <div className="relative">
                    <img 
                      src={track.cover_url} 
                      alt={track.album}
                      className="w-10 h-10 rounded object-cover flex-shrink-0"
                    />
                    {isCurrentTrack && (
                      <div className="absolute inset-0 bg-black/30 rounded flex items-center justify-center">
                        {isThisPlaying ? (
                          <Pause size={16} className="text-white" />
                        ) : (
                          <Play size={16} className="text-white" fill="currentColor" />
                        )}
                      </div>
                    )}
                  </div>
                  <div className="min-w-0">
                    <div className={`font-medium truncate ${isCurrentTrack ? 'text-green-400' : 'text-white'}`}>
                      {track.title}
                    </div>
                    <div className="text-sm text-white/60 truncate">{track.artist}</div>
                  </div>
                </div>
                
                {/* Album */}
                <div className="col-span-4 hidden sm:block text-sm text-white/60 truncate">
                  {track.album}
                </div>
              
                {/* Duration */}
                <div className="col-span-1 text-right text-sm text-white/60">
                  {formatDuration(track.duration_seconds)}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}

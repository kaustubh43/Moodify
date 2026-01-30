import React from 'react';

export function MoodCard({ mood, isSelected, onClick }) {
  return (
    <button
      onClick={onClick}
      className={`mood-card relative p-6 rounded-2xl cursor-pointer overflow-hidden group
        ${isSelected 
          ? 'ring-2 ring-white/50 shadow-2xl scale-105' 
          : 'hover:ring-1 hover:ring-white/30'
        }`}
      style={{
        background: mood.gradient || mood.color,
      }}
    >
      {/* Glow effect */}
      <div 
        className="absolute inset-0 opacity-0 group-hover:opacity-30 transition-opacity duration-300"
        style={{
          background: `radial-gradient(circle at center, white 0%, transparent 70%)`,
        }}
      />
      
      {/* Content */}
      <div className="relative z-10 text-center">
        <span className="text-5xl mb-3 block animate-float">{mood.emoji}</span>
        <h3 className="text-xl font-bold text-white mb-1 drop-shadow-lg">
          {mood.name}
        </h3>
        <p className="text-sm text-white/80 drop-shadow">
          {mood.description}
        </p>
      </div>
      
      {/* Selected indicator */}
      {isSelected && (
        <div className="absolute top-3 right-3 w-6 h-6 bg-white rounded-full flex items-center justify-center shadow-lg animate-scale-in">
          <svg className="w-4 h-4 text-gray-900" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
          </svg>
        </div>
      )}
    </button>
  );
}

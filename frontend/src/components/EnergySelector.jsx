import React from 'react';

export function EnergySelector({ levels, selectedLevel, onSelect }) {
  return (
    <div className="flex flex-col sm:flex-row gap-3 justify-center">
      {levels.map((level) => (
        <button
          key={level.id}
          onClick={() => onSelect(level.id)}
          className={`px-6 py-3 rounded-xl transition-all duration-300 flex items-center gap-3
            ${selectedLevel === level.id
              ? 'bg-white text-gray-900 shadow-lg shadow-white/20 scale-105'
              : 'glass hover:bg-white/20 text-white'
            }`}
        >
          <span className="text-2xl">{level.icon}</span>
          <div className="text-left">
            <div className="font-semibold">{level.name}</div>
            <div className={`text-xs ${selectedLevel === level.id ? 'text-gray-600' : 'text-white/60'}`}>
              {level.description}
            </div>
          </div>
        </button>
      ))}
    </div>
  );
}

import React from 'react';
import { Music } from 'lucide-react';

export function LoadingSpinner() {
  return (
    <div className="flex flex-col items-center justify-center py-20 animate-fade-in-up">
      <div className="relative">
        {/* Outer ring */}
        <div className="w-24 h-24 rounded-full border-4 border-white/10 animate-pulse" />
        
        {/* Inner spinning element */}
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="w-16 h-16 rounded-full bg-gradient-to-r from-indigo-500 to-purple-600 animate-spin-slow flex items-center justify-center">
            <Music className="w-8 h-8 text-white" />
          </div>
        </div>
        
        {/* Decorative dots */}
        <div className="absolute -top-2 left-1/2 transform -translate-x-1/2 w-3 h-3 bg-yellow-400 rounded-full animate-bounce" />
        <div className="absolute -bottom-2 left-1/2 transform -translate-x-1/2 w-3 h-3 bg-pink-400 rounded-full animate-bounce delay-100" />
        <div className="absolute top-1/2 -left-2 transform -translate-y-1/2 w-3 h-3 bg-cyan-400 rounded-full animate-bounce delay-200" />
        <div className="absolute top-1/2 -right-2 transform -translate-y-1/2 w-3 h-3 bg-green-400 rounded-full animate-bounce delay-300" />
      </div>
      
      <p className="mt-8 text-lg text-white/70 font-medium">
        Curating your perfect playlist...
      </p>
      <p className="mt-2 text-sm text-white/50">
        Matching tracks to your mood
      </p>
    </div>
  );
}

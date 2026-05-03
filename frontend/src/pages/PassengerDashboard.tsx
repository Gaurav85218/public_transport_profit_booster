import React, { useState } from 'react';
import { Search, MapPin, Clock, DollarSign } from 'lucide-react';
import { useApi } from '../hooks/useApi';
import { analyticsAPI } from '../services/api';

export const PassengerDashboard: React.FC = () => {
  const [source, setSource] = useState('');
  const [destination, setDestination] = useState('');
  const { data: summary } = useApi('/analytics/summary');

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    // Search logic will be implemented in Phase 4
    console.log('Searching routes:', { source, destination });
  };

  return (
    <div className="space-y-8">
      {/* Search Section */}
      <section className="bg-white rounded-lg shadow p-8">
        <h2 className="text-2xl font-bold mb-6">Search Routes</h2>
        <form onSubmit={handleSearch} className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                <MapPin className="w-4 h-4 inline mr-2" />
                From
              </label>
              <input
                type="text"
                value={source}
                onChange={(e) => setSource(e.target.value)}
                placeholder="Enter source"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                <MapPin className="w-4 h-4 inline mr-2" />
                To
              </label>
              <input
                type="text"
                value={destination}
                onChange={(e) => setDestination(e.target.value)}
                placeholder="Enter destination"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                <Clock className="w-4 h-4 inline mr-2" />
                Date
              </label>
              <input
                type="date"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent"
              />
            </div>
          </div>
          <button
            type="submit"
            className="w-full bg-primary text-white py-2 rounded-lg font-semibold hover:bg-secondary transition flex items-center justify-center gap-2"
          >
            <Search className="w-4 h-4" />
            Search Routes
          </button>
        </form>
      </section>

      {/* Quick Stats */}
      <section className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Total Routes</p>
              <p className="text-3xl font-bold text-primary">
                {summary?.total_routes || 0}
              </p>
            </div>
            <MapPin className="w-12 h-12 text-primary opacity-20" />
          </div>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Active Vehicles</p>
              <p className="text-3xl font-bold text-primary">
                {summary?.total_vehicles || 0}
              </p>
            </div>
            <DollarSign className="w-12 h-12 text-primary opacity-20" />
          </div>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Total Bookings</p>
              <p className="text-3xl font-bold text-primary">
                {summary?.total_bookings || 0}
              </p>
            </div>
            <Clock className="w-12 h-12 text-primary opacity-20" />
          </div>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Avg Rating</p>
              <p className="text-3xl font-bold text-primary">
                {summary?.average_rating?.toFixed(1) || '0.0'}★
              </p>
            </div>
            <Search className="w-12 h-12 text-primary opacity-20" />
          </div>
        </div>
      </section>

      {/* Upcoming Trips */}
      <section className="bg-white rounded-lg shadow p-8">
        <h3 className="text-xl font-bold mb-6">Your Upcoming Trips</h3>
        <div className="text-center py-12 text-gray-500">
          <p>No upcoming trips. Search and book a route to get started!</p>
        </div>
      </section>
    </div>
  );
};

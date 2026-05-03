import React from 'react';
import { Link } from 'react-router-dom';
import { Bus, BarChart3, ArrowRight } from 'lucide-react';

export const Home: React.FC = () => {
  return (
    <div className="space-y-12">
      {/* Hero Section */}
      <section className="bg-gradient-to-r from-primary to-secondary text-white rounded-lg p-12">
        <div className="max-w-2xl">
          <h2 className="text-4xl font-bold mb-4">
            Smart Transport Management System
          </h2>
          <p className="text-lg mb-8 opacity-90">
            Optimize routes, increase profitability, and enhance passenger experience with real-time analytics and intelligent booking management.
          </p>
          <div className="flex gap-4">
            <Link
              to="/passenger"
              className="bg-white text-primary px-6 py-3 rounded-lg font-semibold hover:bg-gray-100 transition flex items-center gap-2"
            >
              Passenger Portal <ArrowRight className="w-4 h-4" />
            </Link>
            <Link
              to="/provider"
              className="bg-accent text-white px-6 py-3 rounded-lg font-semibold hover:bg-yellow-600 transition flex items-center gap-2"
            >
              Provider Portal <ArrowRight className="w-4 h-4" />
            </Link>
          </div>
        </div>
      </section>

      {/* Features Grid */}
      <section>
        <h3 className="text-3xl font-bold mb-8">Key Features</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Passenger Features */}
          <div className="bg-white p-8 rounded-lg shadow">
            <div className="flex items-center gap-3 mb-4">
              <Bus className="w-8 h-8 text-primary" />
              <h4 className="text-xl font-bold">Passenger Portal</h4>
            </div>
            <ul className="space-y-2 text-gray-600">
              <li>✓ Search and book routes</li>
              <li>✓ Real-time vehicle tracking</li>
              <li>✓ Seat availability check</li>
              <li>✓ Booking history management</li>
              <li>✓ Live ETA updates</li>
              <li>✓ Feedback & ratings</li>
            </ul>
          </div>

          {/* Provider Features */}
          <div className="bg-white p-8 rounded-lg shadow">
            <div className="flex items-center gap-3 mb-4">
              <BarChart3 className="w-8 h-8 text-accent" />
              <h4 className="text-xl font-bold">Provider Portal</h4>
            </div>
            <ul className="space-y-2 text-gray-600">
              <li>✓ Fleet management</li>
              <li>✓ Route optimization</li>
              <li>✓ Revenue analytics</li>
              <li>✓ Booking dashboard</li>
              <li>✓ Popular routes analysis</li>
              <li>✓ Customer feedback management</li>
            </ul>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="bg-gray-100 rounded-lg p-12">
        <h3 className="text-3xl font-bold mb-8 text-center">Platform Statistics</h3>
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
          <div className="bg-white p-6 rounded-lg text-center">
            <div className="text-3xl font-bold text-primary mb-2">500+</div>
            <p className="text-gray-600">Active Routes</p>
          </div>
          <div className="bg-white p-6 rounded-lg text-center">
            <div className="text-3xl font-bold text-primary mb-2">10K+</div>
            <p className="text-gray-600">Daily Bookings</p>
          </div>
          <div className="bg-white p-6 rounded-lg text-center">
            <div className="text-3xl font-bold text-primary mb-2">50K+</div>
            <p className="text-gray-600">Active Users</p>
          </div>
          <div className="bg-white p-6 rounded-lg text-center">
            <div className="text-3xl font-bold text-primary mb-2">4.8★</div>
            <p className="text-gray-600">Average Rating</p>
          </div>
        </div>
      </section>
    </div>
  );
};

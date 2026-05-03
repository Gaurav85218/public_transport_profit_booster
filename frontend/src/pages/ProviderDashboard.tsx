import React from 'react';
import { BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { useApi } from '../hooks/useApi';
import { TrendingUp, Users, DollarSign, Zap } from 'lucide-react';

export const ProviderDashboard: React.FC = () => {
  const { data: summary } = useApi('/analytics/summary');
  const { data: revenue } = useApi('/analytics/revenue?days=30');
  const { data: popularRoutes } = useApi('/analytics/popular-routes?limit=5');
  const { data: trends } = useApi('/analytics/passenger-trends?days=30');

  // Sample data for charts
  const chartData = trends ? trends.slice(-7) : [];
  const routeData = popularRoutes || [];

  const COLORS = ['#2563eb', '#1e40af', '#f59e0b', '#ef4444', '#10b981'];

  return (
    <div className="space-y-8">
      {/* KPI Cards */}
      <section className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Total Vehicles</p>
              <p className="text-3xl font-bold text-primary">
                {summary?.total_vehicles || 0}
              </p>
            </div>
            <Zap className="w-12 h-12 text-primary opacity-20" />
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
            <Users className="w-12 h-12 text-primary opacity-20" />
          </div>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Today's Revenue</p>
              <p className="text-3xl font-bold text-primary">
                ${summary?.today_revenue?.toFixed(2) || '0.00'}
              </p>
            </div>
            <DollarSign className="w-12 h-12 text-primary opacity-20" />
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
            <TrendingUp className="w-12 h-12 text-primary opacity-20" />
          </div>
        </div>
      </section>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Passenger Trends */}
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-bold mb-4">Passenger Trends (Last 7 Days)</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="count" stroke="#2563eb" name="Passengers" />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {/* Revenue Summary */}
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-bold mb-4">Revenue Summary</h3>
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Total Revenue (30 days)</span>
              <span className="text-2xl font-bold text-primary">
                ${revenue?.total_revenue?.toFixed(2) || '0.00'}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Total Bookings</span>
              <span className="text-2xl font-bold text-primary">
                {revenue?.total_bookings || 0}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Average Fare</span>
              <span className="text-2xl font-bold text-primary">
                ${revenue?.average_fare?.toFixed(2) || '0.00'}
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Popular Routes */}
      <div className="bg-white p-6 rounded-lg shadow">
        <h3 className="text-lg font-bold mb-4">Popular Routes</h3>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-900">Route</th>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-900">Source</th>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-900">Destination</th>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-900">Bookings</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-200">
              {routeData.length > 0 ? (
                routeData.map((route: any, idx: number) => (
                  <tr key={idx} className="hover:bg-gray-50">
                    <td className="px-6 py-4 text-sm text-gray-900">{route.route_number}</td>
                    <td className="px-6 py-4 text-sm text-gray-600">{route.source}</td>
                    <td className="px-6 py-4 text-sm text-gray-600">{route.destination}</td>
                    <td className="px-6 py-4 text-sm font-semibold text-primary">{route.booking_count}</td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan={4} className="px-6 py-4 text-center text-gray-500">
                    No route data available
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

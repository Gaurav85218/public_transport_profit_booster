import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Vehicles API
export const vehiclesAPI = {
  getAll: (skip = 0, limit = 100) => api.get('/vehicles', { params: { skip, limit } }),
  getActive: () => api.get('/vehicles/active'),
  getById: (id: number) => api.get(`/vehicles/${id}`),
  create: (data: any) => api.post('/vehicles', data),
  update: (id: number, data: any) => api.put(`/vehicles/${id}`, data),
  delete: (id: number) => api.delete(`/vehicles/${id}`),
};

// Routes API
export const routesAPI = {
  getAll: (skip = 0, limit = 100) => api.get('/routes', { params: { skip, limit } }),
  getById: (id: number) => api.get(`/routes/${id}`),
  search: (source: string, destination: string) => 
    api.get('/routes/search', { params: { source, destination } }),
  create: (data: any) => api.post('/routes', data),
  update: (id: number, data: any) => api.put(`/routes/${id}`, data),
  delete: (id: number) => api.delete(`/routes/${id}`),
};

// Bookings API
export const bookingsAPI = {
  getAll: (skip = 0, limit = 100) => api.get('/bookings', { params: { skip, limit } }),
  getById: (id: number) => api.get(`/bookings/${id}`),
  getByPassenger: (email: string) => api.get(`/bookings/passenger/${email}`),
  create: (data: any) => api.post('/bookings', data),
  cancel: (id: number) => api.post(`/bookings/${id}/cancel`),
  delete: (id: number) => api.delete(`/bookings/${id}`),
  getAvailableSeats: (routeId: number, travelDate: string) =>
    api.get(`/bookings/route/${routeId}/available-seats`, { params: { travel_date: travelDate } }),
};

// Feedback API
export const feedbackAPI = {
  getAll: (skip = 0, limit = 100) => api.get('/feedback', { params: { skip, limit } }),
  getById: (id: number) => api.get(`/feedback/${id}`),
  getByBooking: (bookingId: number) => api.get(`/feedback/booking/${bookingId}`),
  create: (data: any) => api.post('/feedback', data),
  getAverageRating: () => api.get('/feedback/rating/average'),
};

// Analytics API
export const analyticsAPI = {
  getSummary: () => api.get('/analytics/summary'),
  getRevenue: (days = 30) => api.get('/analytics/revenue', { params: { days } }),
  getPopularRoutes: (limit = 10) => api.get('/analytics/popular-routes', { params: { limit } }),
  getPassengerTrends: (days = 30) => api.get('/analytics/passenger-trends', { params: { days } }),
};

export default api;

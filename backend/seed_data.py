"""
Sample data seeding script for Public Transport Profit Booster
Run this script to populate the database with sample data
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000"

def create_vehicles():
    """Create sample vehicles"""
    vehicles = [
        {
            "registration_number": "BUS001",
            "vehicle_type": "Bus",
            "capacity": 50,
            "driver_name": "John Doe"
        },
        {
            "registration_number": "BUS002",
            "vehicle_type": "Bus",
            "capacity": 45,
            "driver_name": "Jane Smith"
        },
        {
            "registration_number": "METRO001",
            "vehicle_type": "Metro",
            "capacity": 200,
            "driver_name": "Mike Johnson"
        },
        {
            "registration_number": "TRAIN001",
            "vehicle_type": "Train",
            "capacity": 500,
            "driver_name": "Sarah Williams"
        },
        {
            "registration_number": "BUS003",
            "vehicle_type": "Bus",
            "capacity": 55,
            "driver_name": "Robert Brown"
        }
    ]
    
    created_vehicles = []
    for vehicle in vehicles:
        try:
            response = requests.post(f"{BASE_URL}/vehicles", json=vehicle)
            if response.status_code == 200:
                created_vehicles.append(response.json())
                print(f"✓ Created vehicle: {vehicle['registration_number']}")
            else:
                print(f"✗ Failed to create vehicle: {vehicle['registration_number']}")
        except Exception as e:
            print(f"✗ Error creating vehicle: {e}")
    
    return created_vehicles

def create_routes(vehicles):
    """Create sample routes"""
    if not vehicles:
        print("No vehicles available to create routes")
        return []
    
    routes = [
        {
            "route_number": "R001",
            "source": "Central Station",
            "destination": "Airport",
            "distance": 25.5,
            "estimated_duration": 45,
            "base_fare": 150.0,
            "vehicle_id": vehicles[0]["id"],
            "departure_time": "08:00:00",
            "arrival_time": "08:45:00",
            "stops": [
                {"stop_name": "Main Street", "latitude": 40.7128, "longitude": -74.0060, "stop_order": 1, "arrival_time": "08:10:00"},
                {"stop_name": "Park Avenue", "latitude": 40.7614, "longitude": -73.9776, "stop_order": 2, "arrival_time": "08:25:00"},
                {"stop_name": "Terminal 1", "latitude": 40.7769, "longitude": -73.8740, "stop_order": 3, "arrival_time": "08:45:00"}
            ]
        },
        {
            "route_number": "R002",
            "source": "Downtown",
            "destination": "Uptown",
            "distance": 15.0,
            "estimated_duration": 30,
            "base_fare": 100.0,
            "vehicle_id": vehicles[1]["id"],
            "departure_time": "09:00:00",
            "arrival_time": "09:30:00",
            "stops": [
                {"stop_name": "City Center", "latitude": 40.7580, "longitude": -73.9855, "stop_order": 1, "arrival_time": "09:10:00"},
                {"stop_name": "Broadway", "latitude": 40.7505, "longitude": -73.9972, "stop_order": 2, "arrival_time": "09:20:00"},
                {"stop_name": "Uptown Hub", "latitude": 40.7829, "longitude": -73.9654, "stop_order": 3, "arrival_time": "09:30:00"}
            ]
        },
        {
            "route_number": "R003",
            "source": "East Side",
            "destination": "West Side",
            "distance": 20.0,
            "estimated_duration": 40,
            "base_fare": 120.0,
            "vehicle_id": vehicles[2]["id"],
            "departure_time": "10:00:00",
            "arrival_time": "10:40:00",
            "stops": [
                {"stop_name": "East Terminal", "latitude": 40.7489, "longitude": -73.9680, "stop_order": 1, "arrival_time": "10:15:00"},
                {"stop_name": "Central Park", "latitude": 40.7829, "longitude": -73.9654, "stop_order": 2, "arrival_time": "10:25:00"},
                {"stop_name": "West Terminal", "latitude": 40.7505, "longitude": -74.0055, "stop_order": 3, "arrival_time": "10:40:00"}
            ]
        },
        {
            "route_number": "R004",
            "source": "North Station",
            "destination": "South Station",
            "distance": 30.0,
            "estimated_duration": 50,
            "base_fare": 180.0,
            "vehicle_id": vehicles[3]["id"],
            "departure_time": "07:00:00",
            "arrival_time": "07:50:00",
            "stops": [
                {"stop_name": "North Hub", "latitude": 40.8448, "longitude": -73.8648, "stop_order": 1, "arrival_time": "07:20:00"},
                {"stop_name": "Midtown", "latitude": 40.7580, "longitude": -73.9855, "stop_order": 2, "arrival_time": "07:35:00"},
                {"stop_name": "South Hub", "latitude": 40.7061, "longitude": -74.0088, "stop_order": 3, "arrival_time": "07:50:00"}
            ]
        },
        {
            "route_number": "R005",
            "source": "Airport",
            "destination": "City Center",
            "distance": 28.0,
            "estimated_duration": 45,
            "base_fare": 160.0,
            "vehicle_id": vehicles[4]["id"],
            "departure_time": "06:00:00",
            "arrival_time": "06:45:00",
            "stops": [
                {"stop_name": "Terminal 2", "latitude": 40.7769, "longitude": -73.8740, "stop_order": 1, "arrival_time": "06:15:00"},
                {"stop_name": "Highway Exit", "latitude": 40.7614, "longitude": -73.9776, "stop_order": 2, "arrival_time": "06:30:00"},
                {"stop_name": "City Center", "latitude": 40.7580, "longitude": -73.9855, "stop_order": 3, "arrival_time": "06:45:00"}
            ]
        }
    ]
    
    created_routes = []
    for route in routes:
        try:
            response = requests.post(f"{BASE_URL}/routes", json=route)
            if response.status_code == 200:
                created_routes.append(response.json())
                print(f"✓ Created route: {route['route_number']} ({route['source']} → {route['destination']})")
            else:
                print(f"✗ Failed to create route: {route['route_number']}")
        except Exception as e:
            print(f"✗ Error creating route: {e}")
    
    return created_routes

def create_bookings(routes):
    """Create sample bookings"""
    if not routes:
        print("No routes available to create bookings")
        return []
    
    travel_date = (datetime.now() + timedelta(days=1)).isoformat()
    
    bookings = [
        {
            "route_id": routes[0]["id"],
            "vehicle_id": routes[0]["vehicle_id"],
            "passenger_name": "Alice Johnson",
            "passenger_email": "alice@example.com",
            "passenger_phone": "9876543210",
            "seat_number": "1A",
            "travel_date": travel_date
        },
        {
            "route_id": routes[0]["id"],
            "vehicle_id": routes[0]["vehicle_id"],
            "passenger_name": "Bob Smith",
            "passenger_email": "bob@example.com",
            "passenger_phone": "9876543211",
            "seat_number": "1B",
            "travel_date": travel_date
        },
        {
            "route_id": routes[1]["id"],
            "vehicle_id": routes[1]["vehicle_id"],
            "passenger_name": "Carol White",
            "passenger_email": "carol@example.com",
            "passenger_phone": "9876543212",
            "seat_number": "2A",
            "travel_date": travel_date
        },
        {
            "route_id": routes[1]["id"],
            "vehicle_id": routes[1]["vehicle_id"],
            "passenger_name": "David Brown",
            "passenger_email": "david@example.com",
            "passenger_phone": "9876543213",
            "seat_number": "2B",
            "travel_date": travel_date
        },
        {
            "route_id": routes[2]["id"],
            "vehicle_id": routes[2]["vehicle_id"],
            "passenger_name": "Emma Davis",
            "passenger_email": "emma@example.com",
            "passenger_phone": "9876543214",
            "seat_number": "3A",
            "travel_date": travel_date
        },
        {
            "route_id": routes[2]["id"],
            "vehicle_id": routes[2]["vehicle_id"],
            "passenger_name": "Frank Miller",
            "passenger_email": "frank@example.com",
            "passenger_phone": "9876543215",
            "seat_number": "3B",
            "travel_date": travel_date
        },
        {
            "route_id": routes[3]["id"],
            "vehicle_id": routes[3]["vehicle_id"],
            "passenger_name": "Grace Lee",
            "passenger_email": "grace@example.com",
            "passenger_phone": "9876543216",
            "seat_number": "4A",
            "travel_date": travel_date
        },
        {
            "route_id": routes[4]["id"],
            "vehicle_id": routes[4]["vehicle_id"],
            "passenger_name": "Henry Wilson",
            "passenger_email": "henry@example.com",
            "passenger_phone": "9876543217",
            "seat_number": "5A",
            "travel_date": travel_date
        }
    ]
    
    created_bookings = []
    for booking in bookings:
        try:
            response = requests.post(f"{BASE_URL}/bookings", json=booking)
            if response.status_code == 200:
                created_bookings.append(response.json())
                print(f"✓ Created booking: {booking['passenger_name']} (Ref: {response.json()['booking_reference']})")
            else:
                print(f"✗ Failed to create booking for: {booking['passenger_name']}")
        except Exception as e:
            print(f"✗ Error creating booking: {e}")
    
    return created_bookings

def create_feedback(bookings):
    """Create sample feedback"""
    if not bookings:
        print("No bookings available to create feedback")
        return []
    
    feedback_list = [
        {
            "booking_id": bookings[0]["id"],
            "passenger_name": "Alice Johnson",
            "passenger_email": "alice@example.com",
            "rating": 4.5,
            "vehicle_cleanliness_rating": 4.0,
            "comment": "Great service! The bus was on time and comfortable."
        },
        {
            "booking_id": bookings[1]["id"],
            "passenger_name": "Bob Smith",
            "passenger_email": "bob@example.com",
            "rating": 5.0,
            "vehicle_cleanliness_rating": 5.0,
            "comment": "Excellent experience! Very professional driver."
        },
        {
            "booking_id": bookings[2]["id"],
            "passenger_name": "Carol White",
            "passenger_email": "carol@example.com",
            "rating": 4.0,
            "vehicle_cleanliness_rating": 3.5,
            "comment": "Good service, could be cleaner."
        },
        {
            "booking_id": bookings[3]["id"],
            "passenger_name": "David Brown",
            "passenger_email": "david@example.com",
            "rating": 4.5,
            "vehicle_cleanliness_rating": 4.5,
            "comment": "Very satisfied with the journey."
        },
        {
            "booking_id": bookings[4]["id"],
            "passenger_name": "Emma Davis",
            "passenger_email": "emma@example.com",
            "rating": 5.0,
            "vehicle_cleanliness_rating": 5.0,
            "comment": "Perfect! Will definitely use again."
        },
        {
            "booking_id": bookings[5]["id"],
            "passenger_name": "Frank Miller",
            "passenger_email": "frank@example.com",
            "rating": 3.5,
            "vehicle_cleanliness_rating": 3.0,
            "comment": "Average experience, needs improvement."
        },
        {
            "booking_id": bookings[6]["id"],
            "passenger_name": "Grace Lee",
            "passenger_email": "grace@example.com",
            "rating": 4.5,
            "vehicle_cleanliness_rating": 4.5,
            "comment": "Smooth ride, friendly staff."
        },
        {
            "booking_id": bookings[7]["id"],
            "passenger_name": "Henry Wilson",
            "passenger_email": "henry@example.com",
            "rating": 5.0,
            "vehicle_cleanliness_rating": 5.0,
            "comment": "Outstanding service! Highly recommended."
        }
    ]
    
    created_feedback = []
    for feedback in feedback_list:
        try:
            response = requests.post(f"{BASE_URL}/feedback", json=feedback)
            if response.status_code == 200:
                created_feedback.append(response.json())
                print(f"✓ Created feedback from: {feedback['passenger_name']} (Rating: {feedback['rating']}★)")
            else:
                print(f"✗ Failed to create feedback from: {feedback['passenger_name']}")
        except Exception as e:
            print(f"✗ Error creating feedback: {e}")
    
    return created_feedback

def main():
    """Main function to seed all data"""
    print("\n" + "="*80)
    print("🚍 PUBLIC TRANSPORT PROFIT BOOSTER - SAMPLE DATA SEEDING")
    print("="*80 + "\n")
    
    print("📊 Creating Sample Data...\n")
    
    print("1️⃣  Creating Vehicles...")
    print("-" * 80)
    vehicles = create_vehicles()
    print(f"✓ Created {len(vehicles)} vehicles\n")
    
    print("2️⃣  Creating Routes...")
    print("-" * 80)
    routes = create_routes(vehicles)
    print(f"✓ Created {len(routes)} routes\n")
    
    print("3️⃣  Creating Bookings...")
    print("-" * 80)
    bookings = create_bookings(routes)
    print(f"✓ Created {len(bookings)} bookings\n")
    
    print("4️⃣  Creating Feedback...")
    print("-" * 80)
    feedback = create_feedback(bookings)
    print(f"✓ Created {len(feedback)} feedback entries\n")
    
    print("="*80)
    print("✅ SAMPLE DATA SEEDING COMPLETE!")
    print("="*80)
    print(f"\n📈 Summary:")
    print(f"   • Vehicles: {len(vehicles)}")
    print(f"   • Routes: {len(routes)}")
    print(f"   • Bookings: {len(bookings)}")
    print(f"   • Feedback: {len(feedback)}")
    print(f"\n🌐 Access the application:")
    print(f"   • Frontend: http://localhost:3000")
    print(f"   • API Docs: http://localhost:8000/docs")
    print(f"   • Provider Dashboard: http://localhost:3000/provider")
    print(f"   • Passenger Dashboard: http://localhost:3000/passenger")
    print("\n")

if __name__ == "__main__":
    main()

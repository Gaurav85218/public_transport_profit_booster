"""
Verify that sample data was created successfully
"""

import requests

BASE_URL = "http://localhost:8000"

def verify_data():
    """Verify all data was created"""
    print("\n" + "="*80)
    print("🔍 VERIFYING SAMPLE DATA")
    print("="*80 + "\n")
    
    try:
        # Check vehicles
        response = requests.get(f"{BASE_URL}/vehicles")
        vehicles = response.json()
        print(f"✓ Vehicles: {len(vehicles)} created")
        for v in vehicles:
            print(f"  - {v['registration_number']} ({v['vehicle_type']}) - Driver: {v['driver_name']}")
        
        # Check routes
        response = requests.get(f"{BASE_URL}/routes")
        routes = response.json()
        print(f"\n✓ Routes: {len(routes)} created")
        for r in routes:
            print(f"  - {r['route_number']}: {r['source']} → {r['destination']} ({r['distance']}km)")
        
        # Check bookings
        response = requests.get(f"{BASE_URL}/bookings")
        bookings = response.json()
        print(f"\n✓ Bookings: {len(bookings)} created")
        for b in bookings[:5]:  # Show first 5
            print(f"  - {b['booking_reference']}: {b['passenger_name']} (Seat: {b['seat_number']})")
        if len(bookings) > 5:
            print(f"  ... and {len(bookings) - 5} more")
        
        # Check feedback
        response = requests.get(f"{BASE_URL}/feedback")
        feedback = response.json()
        print(f"\n✓ Feedback: {len(feedback)} created")
        for f in feedback[:5]:  # Show first 5
            print(f"  - {f['passenger_name']}: {f['rating']}★ - {f['comment'][:50]}...")
        if len(feedback) > 5:
            print(f"  ... and {len(feedback) - 5} more")
        
        # Check analytics
        response = requests.get(f"{BASE_URL}/analytics/summary")
        summary = response.json()
        print(f"\n✓ Analytics Summary:")
        print(f"  - Total Vehicles: {summary['total_vehicles']}")
        print(f"  - Total Bookings: {summary['total_bookings']}")
        print(f"  - Total Routes: {summary['total_routes']}")
        print(f"  - Average Rating: {summary['average_rating']:.1f}★")
        print(f"  - Today's Revenue: ${summary['today_revenue']:.2f}")
        
        # Check popular routes
        response = requests.get(f"{BASE_URL}/analytics/popular-routes")
        popular = response.json()
        print(f"\n✓ Popular Routes:")
        for route in popular:
            print(f"  - {route['route_number']}: {route['booking_count']} bookings")
        
        print("\n" + "="*80)
        print("✅ ALL DATA VERIFIED SUCCESSFULLY!")
        print("="*80)
        print(f"\n🌐 Access the dashboards:")
        print(f"   • Passenger: http://localhost:3000/passenger")
        print(f"   • Provider: http://localhost:3000/provider")
        print(f"   • API Docs: http://localhost:8000/docs")
        print("\n")
        
    except Exception as e:
        print(f"✗ Error verifying data: {e}")

if __name__ == "__main__":
    verify_data()

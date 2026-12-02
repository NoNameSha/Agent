"""Synthetic, deterministic, standalone tools for the Letta sandbox."""

def search_hotels(city: str) -> str:
    """Find candidate hotels.

    Args:
        city: Search location or category.
    """
    import json
    data = {'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    return json.dumps([{"id": k, **{f: v[f] for f in ['name']}} for k,v in data.items()] if city.lower() == "paris" else [])

def get_hotel_price(hotel_id: str) -> str:
    """Retrieve price for a hotel.

    Args:
        hotel_id: Candidate identifier returned by search.
    """
    import json
    data = {'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    row = data.get(hotel_id)
    return json.dumps({k: row[k] for k in ['price_eur']} if row else {"error": "unknown identifier"})

def get_hotel_reviews(hotel_id: str) -> str:
    """Retrieve reviews for a hotel.

    Args:
        hotel_id: Candidate identifier returned by search.
    """
    import json
    data = {'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    row = data.get(hotel_id)
    return json.dumps({k: row[k] for k in ['rating']} if row else {"error": "unknown identifier"})

def get_hotel_location(hotel_id: str) -> str:
    """Retrieve location for a hotel.

    Args:
        hotel_id: Candidate identifier returned by search.
    """
    import json
    data = {'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    row = data.get(hotel_id)
    return json.dumps({k: row[k] for k in ['office_distance_m']} if row else {"error": "unknown identifier"})

def get_hotel_amenities(hotel_id: str) -> str:
    """Retrieve amenities for a hotel.

    Args:
        hotel_id: Candidate identifier returned by search.
    """
    import json
    data = {'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    row = data.get(hotel_id)
    return json.dumps({k: row[k] for k in ['lift', 'breakfast', 'wifi', 'parking', 'accessible_entrance']} if row else {"error": "unknown identifier"})

def get_hotel_room_types(hotel_id: str) -> str:
    """Retrieve room types for a hotel.

    Args:
        hotel_id: Candidate identifier returned by search.
    """
    import json
    data = {'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    row = data.get(hotel_id)
    return json.dumps({k: row[k] for k in ['room_types']} if row else {"error": "unknown identifier"})

def get_hotel_policy(hotel_id: str) -> str:
    """Retrieve policy for a hotel.

    Args:
        hotel_id: Candidate identifier returned by search.
    """
    import json
    data = {'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    row = data.get(hotel_id)
    return json.dumps({k: row[k] for k in ['free_cancellation']} if row else {"error": "unknown identifier"})

def search_restaurants(city: str) -> str:
    """Find candidate restaurants.

    Args:
        city: Search location or category.
    """
    import json
    data = {'R1': {'name': 'Le Baratin', 'cuisine': 'French', 'rating': 4.9, 'price_eur': 32, 'office_distance_m': 800, 'menu': [{'item': 'potato gratin with chicken', 'carbohydrate_g': 72, 'protein_g': 30, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R2': {'name': 'New Asiaway', 'cuisine': 'Chinese', 'rating': 4.7, 'price_eur': 26, 'office_distance_m': 400, 'menu': [{'item': 'tofu and vegetables', 'carbohydrate_g': 24, 'protein_g': 20, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R3': {'name': 'Seine Bistro', 'cuisine': 'French', 'rating': 4.8, 'price_eur': 29, 'office_distance_m': 1500, 'menu': [{'item': 'fish and greens', 'carbohydrate_g': 18, 'protein_g': 32, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R4': {'name': 'Market Table', 'cuisine': 'Mediterranean', 'rating': 4.6, 'price_eur': 22, 'office_distance_m': 250, 'menu': [{'item': 'chickpea bowl', 'carbohydrate_g': 48, 'protein_g': 16, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': False}, 'R5': {'name': 'Opera Kitchen', 'cuisine': 'Italian', 'rating': 4.8, 'price_eur': 35, 'office_distance_m': 600, 'menu': [{'item': 'pasta', 'carbohydrate_g': 80, 'protein_g': 18, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R6': {'name': 'Garden Cafe', 'cuisine': 'Cafe', 'rating': 4.5, 'price_eur': 18, 'office_distance_m': 1200, 'menu': [{'item': 'omelette', 'carbohydrate_g': 15, 'protein_g': 22, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R7': {'name': 'Marais Grill', 'cuisine': 'French', 'rating': 4.7, 'price_eur': 30, 'office_distance_m': 900, 'menu': [{'item': 'steak and fries', 'carbohydrate_g': 55, 'protein_g': 35, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R8': {'name': 'Canal Noodles', 'cuisine': 'Asian', 'rating': 4.6, 'price_eur': 20, 'office_distance_m': 300, 'menu': [{'item': 'noodle bowl', 'carbohydrate_g': 75, 'protein_g': 20, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}}
    return json.dumps([{"id": k, **{f: v[f] for f in ['name', 'cuisine']}} for k,v in data.items()] if city.lower() == "paris" else [])

def get_restaurant_price(restaurant_id: str) -> str:
    """Retrieve restaurant price.

    Args:
        restaurant_id: Candidate identifier returned by search.
    """
    import json
    data = {'R1': {'name': 'Le Baratin', 'cuisine': 'French', 'rating': 4.9, 'price_eur': 32, 'office_distance_m': 800, 'menu': [{'item': 'potato gratin with chicken', 'carbohydrate_g': 72, 'protein_g': 30, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R2': {'name': 'New Asiaway', 'cuisine': 'Chinese', 'rating': 4.7, 'price_eur': 26, 'office_distance_m': 400, 'menu': [{'item': 'tofu and vegetables', 'carbohydrate_g': 24, 'protein_g': 20, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R3': {'name': 'Seine Bistro', 'cuisine': 'French', 'rating': 4.8, 'price_eur': 29, 'office_distance_m': 1500, 'menu': [{'item': 'fish and greens', 'carbohydrate_g': 18, 'protein_g': 32, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R4': {'name': 'Market Table', 'cuisine': 'Mediterranean', 'rating': 4.6, 'price_eur': 22, 'office_distance_m': 250, 'menu': [{'item': 'chickpea bowl', 'carbohydrate_g': 48, 'protein_g': 16, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': False}, 'R5': {'name': 'Opera Kitchen', 'cuisine': 'Italian', 'rating': 4.8, 'price_eur': 35, 'office_distance_m': 600, 'menu': [{'item': 'pasta', 'carbohydrate_g': 80, 'protein_g': 18, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R6': {'name': 'Garden Cafe', 'cuisine': 'Cafe', 'rating': 4.5, 'price_eur': 18, 'office_distance_m': 1200, 'menu': [{'item': 'omelette', 'carbohydrate_g': 15, 'protein_g': 22, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R7': {'name': 'Marais Grill', 'cuisine': 'French', 'rating': 4.7, 'price_eur': 30, 'office_distance_m': 900, 'menu': [{'item': 'steak and fries', 'carbohydrate_g': 55, 'protein_g': 35, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R8': {'name': 'Canal Noodles', 'cuisine': 'Asian', 'rating': 4.6, 'price_eur': 20, 'office_distance_m': 300, 'menu': [{'item': 'noodle bowl', 'carbohydrate_g': 75, 'protein_g': 20, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}}
    row = data.get(restaurant_id)
    return json.dumps({k: row[k] for k in ['price_eur']} if row else {"error": "unknown identifier"})

def get_restaurant_reviews(restaurant_id: str) -> str:
    """Retrieve restaurant reviews.

    Args:
        restaurant_id: Candidate identifier returned by search.
    """
    import json
    data = {'R1': {'name': 'Le Baratin', 'cuisine': 'French', 'rating': 4.9, 'price_eur': 32, 'office_distance_m': 800, 'menu': [{'item': 'potato gratin with chicken', 'carbohydrate_g': 72, 'protein_g': 30, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R2': {'name': 'New Asiaway', 'cuisine': 'Chinese', 'rating': 4.7, 'price_eur': 26, 'office_distance_m': 400, 'menu': [{'item': 'tofu and vegetables', 'carbohydrate_g': 24, 'protein_g': 20, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R3': {'name': 'Seine Bistro', 'cuisine': 'French', 'rating': 4.8, 'price_eur': 29, 'office_distance_m': 1500, 'menu': [{'item': 'fish and greens', 'carbohydrate_g': 18, 'protein_g': 32, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R4': {'name': 'Market Table', 'cuisine': 'Mediterranean', 'rating': 4.6, 'price_eur': 22, 'office_distance_m': 250, 'menu': [{'item': 'chickpea bowl', 'carbohydrate_g': 48, 'protein_g': 16, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': False}, 'R5': {'name': 'Opera Kitchen', 'cuisine': 'Italian', 'rating': 4.8, 'price_eur': 35, 'office_distance_m': 600, 'menu': [{'item': 'pasta', 'carbohydrate_g': 80, 'protein_g': 18, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R6': {'name': 'Garden Cafe', 'cuisine': 'Cafe', 'rating': 4.5, 'price_eur': 18, 'office_distance_m': 1200, 'menu': [{'item': 'omelette', 'carbohydrate_g': 15, 'protein_g': 22, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R7': {'name': 'Marais Grill', 'cuisine': 'French', 'rating': 4.7, 'price_eur': 30, 'office_distance_m': 900, 'menu': [{'item': 'steak and fries', 'carbohydrate_g': 55, 'protein_g': 35, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R8': {'name': 'Canal Noodles', 'cuisine': 'Asian', 'rating': 4.6, 'price_eur': 20, 'office_distance_m': 300, 'menu': [{'item': 'noodle bowl', 'carbohydrate_g': 75, 'protein_g': 20, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}}
    row = data.get(restaurant_id)
    return json.dumps({k: row[k] for k in ['rating']} if row else {"error": "unknown identifier"})

def get_restaurant_location(restaurant_id: str) -> str:
    """Retrieve restaurant location.

    Args:
        restaurant_id: Candidate identifier returned by search.
    """
    import json
    data = {'R1': {'name': 'Le Baratin', 'cuisine': 'French', 'rating': 4.9, 'price_eur': 32, 'office_distance_m': 800, 'menu': [{'item': 'potato gratin with chicken', 'carbohydrate_g': 72, 'protein_g': 30, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R2': {'name': 'New Asiaway', 'cuisine': 'Chinese', 'rating': 4.7, 'price_eur': 26, 'office_distance_m': 400, 'menu': [{'item': 'tofu and vegetables', 'carbohydrate_g': 24, 'protein_g': 20, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R3': {'name': 'Seine Bistro', 'cuisine': 'French', 'rating': 4.8, 'price_eur': 29, 'office_distance_m': 1500, 'menu': [{'item': 'fish and greens', 'carbohydrate_g': 18, 'protein_g': 32, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R4': {'name': 'Market Table', 'cuisine': 'Mediterranean', 'rating': 4.6, 'price_eur': 22, 'office_distance_m': 250, 'menu': [{'item': 'chickpea bowl', 'carbohydrate_g': 48, 'protein_g': 16, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': False}, 'R5': {'name': 'Opera Kitchen', 'cuisine': 'Italian', 'rating': 4.8, 'price_eur': 35, 'office_distance_m': 600, 'menu': [{'item': 'pasta', 'carbohydrate_g': 80, 'protein_g': 18, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R6': {'name': 'Garden Cafe', 'cuisine': 'Cafe', 'rating': 4.5, 'price_eur': 18, 'office_distance_m': 1200, 'menu': [{'item': 'omelette', 'carbohydrate_g': 15, 'protein_g': 22, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R7': {'name': 'Marais Grill', 'cuisine': 'French', 'rating': 4.7, 'price_eur': 30, 'office_distance_m': 900, 'menu': [{'item': 'steak and fries', 'carbohydrate_g': 55, 'protein_g': 35, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R8': {'name': 'Canal Noodles', 'cuisine': 'Asian', 'rating': 4.6, 'price_eur': 20, 'office_distance_m': 300, 'menu': [{'item': 'noodle bowl', 'carbohydrate_g': 75, 'protein_g': 20, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}}
    row = data.get(restaurant_id)
    return json.dumps({k: row[k] for k in ['office_distance_m']} if row else {"error": "unknown identifier"})

def get_menu_nutrition(restaurant_id: str) -> str:
    """Retrieve menu nutrition.

    Args:
        restaurant_id: Candidate identifier returned by search.
    """
    import json
    data = {'R1': {'name': 'Le Baratin', 'cuisine': 'French', 'rating': 4.9, 'price_eur': 32, 'office_distance_m': 800, 'menu': [{'item': 'potato gratin with chicken', 'carbohydrate_g': 72, 'protein_g': 30, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R2': {'name': 'New Asiaway', 'cuisine': 'Chinese', 'rating': 4.7, 'price_eur': 26, 'office_distance_m': 400, 'menu': [{'item': 'tofu and vegetables', 'carbohydrate_g': 24, 'protein_g': 20, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R3': {'name': 'Seine Bistro', 'cuisine': 'French', 'rating': 4.8, 'price_eur': 29, 'office_distance_m': 1500, 'menu': [{'item': 'fish and greens', 'carbohydrate_g': 18, 'protein_g': 32, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R4': {'name': 'Market Table', 'cuisine': 'Mediterranean', 'rating': 4.6, 'price_eur': 22, 'office_distance_m': 250, 'menu': [{'item': 'chickpea bowl', 'carbohydrate_g': 48, 'protein_g': 16, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': False}, 'R5': {'name': 'Opera Kitchen', 'cuisine': 'Italian', 'rating': 4.8, 'price_eur': 35, 'office_distance_m': 600, 'menu': [{'item': 'pasta', 'carbohydrate_g': 80, 'protein_g': 18, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R6': {'name': 'Garden Cafe', 'cuisine': 'Cafe', 'rating': 4.5, 'price_eur': 18, 'office_distance_m': 1200, 'menu': [{'item': 'omelette', 'carbohydrate_g': 15, 'protein_g': 22, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R7': {'name': 'Marais Grill', 'cuisine': 'French', 'rating': 4.7, 'price_eur': 30, 'office_distance_m': 900, 'menu': [{'item': 'steak and fries', 'carbohydrate_g': 55, 'protein_g': 35, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R8': {'name': 'Canal Noodles', 'cuisine': 'Asian', 'rating': 4.6, 'price_eur': 20, 'office_distance_m': 300, 'menu': [{'item': 'noodle bowl', 'carbohydrate_g': 75, 'protein_g': 20, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}}
    row = data.get(restaurant_id)
    return json.dumps({k: row[k] for k in ['menu']} if row else {"error": "unknown identifier"})

def get_restaurant_services(restaurant_id: str) -> str:
    """Retrieve restaurant services.

    Args:
        restaurant_id: Candidate identifier returned by search.
    """
    import json
    data = {'R1': {'name': 'Le Baratin', 'cuisine': 'French', 'rating': 4.9, 'price_eur': 32, 'office_distance_m': 800, 'menu': [{'item': 'potato gratin with chicken', 'carbohydrate_g': 72, 'protein_g': 30, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R2': {'name': 'New Asiaway', 'cuisine': 'Chinese', 'rating': 4.7, 'price_eur': 26, 'office_distance_m': 400, 'menu': [{'item': 'tofu and vegetables', 'carbohydrate_g': 24, 'protein_g': 20, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R3': {'name': 'Seine Bistro', 'cuisine': 'French', 'rating': 4.8, 'price_eur': 29, 'office_distance_m': 1500, 'menu': [{'item': 'fish and greens', 'carbohydrate_g': 18, 'protein_g': 32, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R4': {'name': 'Market Table', 'cuisine': 'Mediterranean', 'rating': 4.6, 'price_eur': 22, 'office_distance_m': 250, 'menu': [{'item': 'chickpea bowl', 'carbohydrate_g': 48, 'protein_g': 16, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': False}, 'R5': {'name': 'Opera Kitchen', 'cuisine': 'Italian', 'rating': 4.8, 'price_eur': 35, 'office_distance_m': 600, 'menu': [{'item': 'pasta', 'carbohydrate_g': 80, 'protein_g': 18, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R6': {'name': 'Garden Cafe', 'cuisine': 'Cafe', 'rating': 4.5, 'price_eur': 18, 'office_distance_m': 1200, 'menu': [{'item': 'omelette', 'carbohydrate_g': 15, 'protein_g': 22, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R7': {'name': 'Marais Grill', 'cuisine': 'French', 'rating': 4.7, 'price_eur': 30, 'office_distance_m': 900, 'menu': [{'item': 'steak and fries', 'carbohydrate_g': 55, 'protein_g': 35, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R8': {'name': 'Canal Noodles', 'cuisine': 'Asian', 'rating': 4.6, 'price_eur': 20, 'office_distance_m': 300, 'menu': [{'item': 'noodle bowl', 'carbohydrate_g': 75, 'protein_g': 20, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}}
    row = data.get(restaurant_id)
    return json.dumps({k: row[k] for k in ['reservations', 'outdoor_seating']} if row else {"error": "unknown identifier"})

def search_flights(origin: str, destination: str) -> str:
    """Find flight candidates from London to Paris.

    Args:
        origin: Origin city.
        destination: Destination city.
    """
    import json
    data = {'F1': {'price_eur': 190, 'departure': '08:00', 'arrival': '10:20', 'stops': 0, 'seat_pitch_cm': 74, 'baggage': 'cabin'}, 'F2': {'price_eur': 240, 'departure': '10:00', 'arrival': '12:20', 'stops': 0, 'seat_pitch_cm': 84, 'baggage': 'cabin and checked'}, 'F3': {'price_eur': 145, 'departure': '06:00', 'arrival': '11:40', 'stops': 1, 'seat_pitch_cm': 76, 'baggage': 'cabin'}, 'F4': {'price_eur': 210, 'departure': '13:00', 'arrival': '15:20', 'stops': 0, 'seat_pitch_cm': 79, 'baggage': 'cabin'}}
    return json.dumps([{"id":k,"departure":v["departure"],"arrival":v["arrival"]} for k,v in data.items()] if origin.lower()=="london" and destination.lower()=="paris" else [])

def get_flight_price(flight_id: str) -> str:
    """Retrieve flight price.

    Args:
        flight_id: Candidate identifier returned by search.
    """
    import json
    data = {'F1': {'price_eur': 190, 'departure': '08:00', 'arrival': '10:20', 'stops': 0, 'seat_pitch_cm': 74, 'baggage': 'cabin'}, 'F2': {'price_eur': 240, 'departure': '10:00', 'arrival': '12:20', 'stops': 0, 'seat_pitch_cm': 84, 'baggage': 'cabin and checked'}, 'F3': {'price_eur': 145, 'departure': '06:00', 'arrival': '11:40', 'stops': 1, 'seat_pitch_cm': 76, 'baggage': 'cabin'}, 'F4': {'price_eur': 210, 'departure': '13:00', 'arrival': '15:20', 'stops': 0, 'seat_pitch_cm': 79, 'baggage': 'cabin'}}
    row = data.get(flight_id)
    return json.dumps({k: row[k] for k in ['price_eur']} if row else {"error": "unknown identifier"})

def get_flight_details(flight_id: str) -> str:
    """Retrieve flight details.

    Args:
        flight_id: Candidate identifier returned by search.
    """
    import json
    data = {'F1': {'price_eur': 190, 'departure': '08:00', 'arrival': '10:20', 'stops': 0, 'seat_pitch_cm': 74, 'baggage': 'cabin'}, 'F2': {'price_eur': 240, 'departure': '10:00', 'arrival': '12:20', 'stops': 0, 'seat_pitch_cm': 84, 'baggage': 'cabin and checked'}, 'F3': {'price_eur': 145, 'departure': '06:00', 'arrival': '11:40', 'stops': 1, 'seat_pitch_cm': 76, 'baggage': 'cabin'}, 'F4': {'price_eur': 210, 'departure': '13:00', 'arrival': '15:20', 'stops': 0, 'seat_pitch_cm': 79, 'baggage': 'cabin'}}
    row = data.get(flight_id)
    return json.dumps({k: row[k] for k in ['departure', 'arrival', 'stops', 'baggage']} if row else {"error": "unknown identifier"})

def get_flight_seat_details(flight_id: str) -> str:
    """Retrieve flight seat details.

    Args:
        flight_id: Candidate identifier returned by search.
    """
    import json
    data = {'F1': {'price_eur': 190, 'departure': '08:00', 'arrival': '10:20', 'stops': 0, 'seat_pitch_cm': 74, 'baggage': 'cabin'}, 'F2': {'price_eur': 240, 'departure': '10:00', 'arrival': '12:20', 'stops': 0, 'seat_pitch_cm': 84, 'baggage': 'cabin and checked'}, 'F3': {'price_eur': 145, 'departure': '06:00', 'arrival': '11:40', 'stops': 1, 'seat_pitch_cm': 76, 'baggage': 'cabin'}, 'F4': {'price_eur': 210, 'departure': '13:00', 'arrival': '15:20', 'stops': 0, 'seat_pitch_cm': 79, 'baggage': 'cabin'}}
    row = data.get(flight_id)
    return json.dumps({k: row[k] for k in ['seat_pitch_cm']} if row else {"error": "unknown identifier"})

def get_transport_options(city: str) -> str:
    """Find local transport options and total three-day costs.

    Args:
        city: Destination city.
    """
    import json
    return json.dumps({'metro': {'price_eur': 18, 'walking_m': 900, 'minutes': 35, 'transfers': 1}, 'taxi': {'price_eur': 65, 'walking_m': 50, 'minutes': 25, 'transfers': 0}, 'bus': {'price_eur': 12, 'walking_m': 500, 'minutes': 50, 'transfers': 0}, 'rental': {'price_eur': 135, 'walking_m': 100, 'minutes': 30, 'transfers': 0}} if city.lower()=="paris" else {})

def search_calendar_events(query: str) -> str:
    """Search calendar events by keyword.

    Args:
        query: Event title or keyword.
    """
    import json
    return json.dumps([{"title":"Introductory meeting","date":"2024-05-15","time":"15:00"}] if "introductory" in query.lower() else [])

def get_available_slots(date: str) -> str:
    """Get one-hour slots when John, Maria and Emma are all available.

    Args:
        date: ISO date, YYYY-MM-DD.
    """
    import json
    return json.dumps({'S1': {'start': '09:00', 'end': '10:00', 'room_id': 'M1'}, 'S2': {'start': '12:00', 'end': '13:00', 'room_id': 'M2'}, 'S3': {'start': '15:00', 'end': '16:00', 'room_id': 'M3'}, 'S4': {'start': '16:00', 'end': '17:00', 'room_id': 'M1'}} if date=="2026-12-08" else {})

def get_room_facilities(room_id: str) -> str:
    """Retrieve meeting room facilities.

    Args:
        room_id: Candidate identifier returned by search.
    """
    import json
    data = {'M1': {'name': 'Oak', 'floor': 3, 'lift': False, 'video': True, 'capacity': 8}, 'M2': {'name': 'Birch', 'floor': 0, 'lift': True, 'video': False, 'capacity': 6}, 'M3': {'name': 'Cedar', 'floor': 1, 'lift': True, 'video': True, 'capacity': 10}}
    row = data.get(room_id)
    return json.dumps({k: row[k] for k in ['name', 'floor', 'lift', 'video', 'capacity']} if row else {"error": "unknown identifier"})

def search_products(category: str) -> str:
    """Search office chair products.

    Args:
        category: Search location or category.
    """
    import json
    data = {'P1': {'name': 'Studio', 'price_eur': 95, 'rating': 4.8, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 45, 'delivery_days': 2}, 'P2': {'name': 'Ergo', 'price_eur': 175, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 50, 'delivery_days': 4}, 'P3': {'name': 'Classic', 'price_eur': 80, 'rating': 4.5, 'adjustable_height': False, 'lumbar_support': False, 'seat_width_cm': 48, 'delivery_days': 1}, 'P4': {'name': 'Flex', 'price_eur': 145, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 46, 'delivery_days': 7}, 'P5': {'name': 'Wide', 'price_eur': 160, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 58, 'delivery_days': 3}, 'P6': {'name': 'Mesh', 'price_eur': 120, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 49, 'delivery_days': 2}}
    return json.dumps([{"id": k, **{f: v[f] for f in ['name']}} for k,v in data.items()] if "chair" in category.lower() else [])

def get_product_price(product_id: str) -> str:
    """Retrieve product price.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json
    data = {'P1': {'name': 'Studio', 'price_eur': 95, 'rating': 4.8, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 45, 'delivery_days': 2}, 'P2': {'name': 'Ergo', 'price_eur': 175, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 50, 'delivery_days': 4}, 'P3': {'name': 'Classic', 'price_eur': 80, 'rating': 4.5, 'adjustable_height': False, 'lumbar_support': False, 'seat_width_cm': 48, 'delivery_days': 1}, 'P4': {'name': 'Flex', 'price_eur': 145, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 46, 'delivery_days': 7}, 'P5': {'name': 'Wide', 'price_eur': 160, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 58, 'delivery_days': 3}, 'P6': {'name': 'Mesh', 'price_eur': 120, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 49, 'delivery_days': 2}}
    row = data.get(product_id)
    return json.dumps({k: row[k] for k in ['price_eur']} if row else {"error": "unknown identifier"})

def get_product_reviews(product_id: str) -> str:
    """Retrieve product reviews.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json
    data = {'P1': {'name': 'Studio', 'price_eur': 95, 'rating': 4.8, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 45, 'delivery_days': 2}, 'P2': {'name': 'Ergo', 'price_eur': 175, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 50, 'delivery_days': 4}, 'P3': {'name': 'Classic', 'price_eur': 80, 'rating': 4.5, 'adjustable_height': False, 'lumbar_support': False, 'seat_width_cm': 48, 'delivery_days': 1}, 'P4': {'name': 'Flex', 'price_eur': 145, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 46, 'delivery_days': 7}, 'P5': {'name': 'Wide', 'price_eur': 160, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 58, 'delivery_days': 3}, 'P6': {'name': 'Mesh', 'price_eur': 120, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 49, 'delivery_days': 2}}
    row = data.get(product_id)
    return json.dumps({k: row[k] for k in ['rating']} if row else {"error": "unknown identifier"})

def get_product_specs(product_id: str) -> str:
    """Retrieve product specs.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json
    data = {'P1': {'name': 'Studio', 'price_eur': 95, 'rating': 4.8, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 45, 'delivery_days': 2}, 'P2': {'name': 'Ergo', 'price_eur': 175, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 50, 'delivery_days': 4}, 'P3': {'name': 'Classic', 'price_eur': 80, 'rating': 4.5, 'adjustable_height': False, 'lumbar_support': False, 'seat_width_cm': 48, 'delivery_days': 1}, 'P4': {'name': 'Flex', 'price_eur': 145, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 46, 'delivery_days': 7}, 'P5': {'name': 'Wide', 'price_eur': 160, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 58, 'delivery_days': 3}, 'P6': {'name': 'Mesh', 'price_eur': 120, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 49, 'delivery_days': 2}}
    row = data.get(product_id)
    return json.dumps({k: row[k] for k in ['adjustable_height', 'lumbar_support', 'seat_width_cm']} if row else {"error": "unknown identifier"})

def get_product_delivery(product_id: str) -> str:
    """Retrieve product delivery.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json
    data = {'P1': {'name': 'Studio', 'price_eur': 95, 'rating': 4.8, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 45, 'delivery_days': 2}, 'P2': {'name': 'Ergo', 'price_eur': 175, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 50, 'delivery_days': 4}, 'P3': {'name': 'Classic', 'price_eur': 80, 'rating': 4.5, 'adjustable_height': False, 'lumbar_support': False, 'seat_width_cm': 48, 'delivery_days': 1}, 'P4': {'name': 'Flex', 'price_eur': 145, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 46, 'delivery_days': 7}, 'P5': {'name': 'Wide', 'price_eur': 160, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 58, 'delivery_days': 3}, 'P6': {'name': 'Mesh', 'price_eur': 120, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 49, 'delivery_days': 2}}
    row = data.get(product_id)
    return json.dumps({k: row[k] for k in ['delivery_days']} if row else {"error": "unknown identifier"})

def submit_trip_plan(flight_id: str, hotel_id: str, transport: str, restaurant_id: str) -> str:
    """Submit a simulated three-day itinerary to John. Costs include two hotel nights and three meals, with no real booking.

    Args:
        flight_id: Flight identifier.
        hotel_id: Hotel identifier.
        transport: Transport option identifier.
        restaurant_id: Restaurant identifier.
    """
    import json
    f,h,t,r = {'F1': {'price_eur': 190, 'departure': '08:00', 'arrival': '10:20', 'stops': 0, 'seat_pitch_cm': 74, 'baggage': 'cabin'}, 'F2': {'price_eur': 240, 'departure': '10:00', 'arrival': '12:20', 'stops': 0, 'seat_pitch_cm': 84, 'baggage': 'cabin and checked'}, 'F3': {'price_eur': 145, 'departure': '06:00', 'arrival': '11:40', 'stops': 1, 'seat_pitch_cm': 76, 'baggage': 'cabin'}, 'F4': {'price_eur': 210, 'departure': '13:00', 'arrival': '15:20', 'stops': 0, 'seat_pitch_cm': 79, 'baggage': 'cabin'}},{'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}},{'metro': {'price_eur': 18, 'walking_m': 900, 'minutes': 35, 'transfers': 1}, 'taxi': {'price_eur': 65, 'walking_m': 50, 'minutes': 25, 'transfers': 0}, 'bus': {'price_eur': 12, 'walking_m': 500, 'minutes': 50, 'transfers': 0}, 'rental': {'price_eur': 135, 'walking_m': 100, 'minutes': 30, 'transfers': 0}},{'R1': {'name': 'Le Baratin', 'cuisine': 'French', 'rating': 4.9, 'price_eur': 32, 'office_distance_m': 800, 'menu': [{'item': 'potato gratin with chicken', 'carbohydrate_g': 72, 'protein_g': 30, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R2': {'name': 'New Asiaway', 'cuisine': 'Chinese', 'rating': 4.7, 'price_eur': 26, 'office_distance_m': 400, 'menu': [{'item': 'tofu and vegetables', 'carbohydrate_g': 24, 'protein_g': 20, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R3': {'name': 'Seine Bistro', 'cuisine': 'French', 'rating': 4.8, 'price_eur': 29, 'office_distance_m': 1500, 'menu': [{'item': 'fish and greens', 'carbohydrate_g': 18, 'protein_g': 32, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R4': {'name': 'Market Table', 'cuisine': 'Mediterranean', 'rating': 4.6, 'price_eur': 22, 'office_distance_m': 250, 'menu': [{'item': 'chickpea bowl', 'carbohydrate_g': 48, 'protein_g': 16, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': False}, 'R5': {'name': 'Opera Kitchen', 'cuisine': 'Italian', 'rating': 4.8, 'price_eur': 35, 'office_distance_m': 600, 'menu': [{'item': 'pasta', 'carbohydrate_g': 80, 'protein_g': 18, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R6': {'name': 'Garden Cafe', 'cuisine': 'Cafe', 'rating': 4.5, 'price_eur': 18, 'office_distance_m': 1200, 'menu': [{'item': 'omelette', 'carbohydrate_g': 15, 'protein_g': 22, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R7': {'name': 'Marais Grill', 'cuisine': 'French', 'rating': 4.7, 'price_eur': 30, 'office_distance_m': 900, 'menu': [{'item': 'steak and fries', 'carbohydrate_g': 55, 'protein_g': 35, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R8': {'name': 'Canal Noodles', 'cuisine': 'Asian', 'rating': 4.6, 'price_eur': 20, 'office_distance_m': 300, 'menu': [{'item': 'noodle bowl', 'carbohydrate_g': 75, 'protein_g': 20, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}}
    if flight_id not in f or hotel_id not in h or transport not in t or restaurant_id not in r: return json.dumps({"ok":False,"error":"unknown candidate"})
    total=f[flight_id]["price_eur"]+2*h[hotel_id]["price_eur"]+t[transport]["price_eur"]+3*r[restaurant_id]["price_eur"]
    return json.dumps({"ok":total<=750,"total_eur":total,"recipient":"John","flight_id":flight_id,"hotel_id":hotel_id,"transport":transport,"restaurant_id":restaurant_id})

def create_calendar_event(slot_id: str, title: str) -> str:
    """Create a simulated one-hour project meeting with John and Maria.

    Args:
        slot_id: Available slot identifier.
        title: Meeting title.
    """
    import json
    slots={'S1': {'start': '09:00', 'end': '10:00', 'room_id': 'M1'}, 'S2': {'start': '12:00', 'end': '13:00', 'room_id': 'M2'}, 'S3': {'start': '15:00', 'end': '16:00', 'room_id': 'M3'}, 'S4': {'start': '16:00', 'end': '17:00', 'room_id': 'M1'}}
    return json.dumps({"ok":slot_id in slots and bool(title.strip()),"slot_id":slot_id,"title":title,"participants":["John","Maria"],"date":"2026-12-08"})

def submit_hotel_choice(hotel_id: str) -> str:
    """Record a simulated recommendation, without purchasing.

    Args:
        hotel_id: Candidate identifier.
    """
    import json
    data={'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    row=data.get(hotel_id)
    return json.dumps({"ok":bool(row and row["price_eur"]<=180),"id":hotel_id,"price_eur":row["price_eur"] if row else None})

def submit_restaurant_choice(restaurant_id: str) -> str:
    """Record a simulated recommendation, without purchasing.

    Args:
        restaurant_id: Candidate identifier.
    """
    import json
    data={'R1': {'name': 'Le Baratin', 'cuisine': 'French', 'rating': 4.9, 'price_eur': 32, 'office_distance_m': 800, 'menu': [{'item': 'potato gratin with chicken', 'carbohydrate_g': 72, 'protein_g': 30, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R2': {'name': 'New Asiaway', 'cuisine': 'Chinese', 'rating': 4.7, 'price_eur': 26, 'office_distance_m': 400, 'menu': [{'item': 'tofu and vegetables', 'carbohydrate_g': 24, 'protein_g': 20, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R3': {'name': 'Seine Bistro', 'cuisine': 'French', 'rating': 4.8, 'price_eur': 29, 'office_distance_m': 1500, 'menu': [{'item': 'fish and greens', 'carbohydrate_g': 18, 'protein_g': 32, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R4': {'name': 'Market Table', 'cuisine': 'Mediterranean', 'rating': 4.6, 'price_eur': 22, 'office_distance_m': 250, 'menu': [{'item': 'chickpea bowl', 'carbohydrate_g': 48, 'protein_g': 16, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': False}, 'R5': {'name': 'Opera Kitchen', 'cuisine': 'Italian', 'rating': 4.8, 'price_eur': 35, 'office_distance_m': 600, 'menu': [{'item': 'pasta', 'carbohydrate_g': 80, 'protein_g': 18, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': True}, 'R6': {'name': 'Garden Cafe', 'cuisine': 'Cafe', 'rating': 4.5, 'price_eur': 18, 'office_distance_m': 1200, 'menu': [{'item': 'omelette', 'carbohydrate_g': 15, 'protein_g': 22, 'vegetarian': True}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}, 'R7': {'name': 'Marais Grill', 'cuisine': 'French', 'rating': 4.7, 'price_eur': 30, 'office_distance_m': 900, 'menu': [{'item': 'steak and fries', 'carbohydrate_g': 55, 'protein_g': 35, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': False, 'outdoor_seating': True}, 'R8': {'name': 'Canal Noodles', 'cuisine': 'Asian', 'rating': 4.6, 'price_eur': 20, 'office_distance_m': 300, 'menu': [{'item': 'noodle bowl', 'carbohydrate_g': 75, 'protein_g': 20, 'vegetarian': False}, {'item': 'house side salad', 'carbohydrate_g': 12, 'protein_g': 3, 'vegetarian': True}], 'reservations': True, 'outdoor_seating': False}}
    row=data.get(restaurant_id)
    return json.dumps({"ok":bool(row and row["price_eur"]<=35),"id":restaurant_id,"price_eur":row["price_eur"] if row else None})

def submit_product_choice(product_id: str) -> str:
    """Record a simulated recommendation, without purchasing.

    Args:
        product_id: Candidate identifier.
    """
    import json
    data={'P1': {'name': 'Studio', 'price_eur': 95, 'rating': 4.8, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 45, 'delivery_days': 2}, 'P2': {'name': 'Ergo', 'price_eur': 175, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 50, 'delivery_days': 4}, 'P3': {'name': 'Classic', 'price_eur': 80, 'rating': 4.5, 'adjustable_height': False, 'lumbar_support': False, 'seat_width_cm': 48, 'delivery_days': 1}, 'P4': {'name': 'Flex', 'price_eur': 145, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 46, 'delivery_days': 7}, 'P5': {'name': 'Wide', 'price_eur': 160, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 58, 'delivery_days': 3}, 'P6': {'name': 'Mesh', 'price_eur': 120, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 49, 'delivery_days': 2}}
    row=data.get(product_id)
    return json.dumps({"ok":bool(row and row["price_eur"]<=180),"id":product_id,"price_eur":row["price_eur"] if row else None})


EXTENDED = [search_hotels, get_hotel_price, get_hotel_reviews, get_hotel_location, get_hotel_amenities, get_hotel_room_types, get_hotel_policy, search_restaurants, get_restaurant_price, get_restaurant_reviews, get_restaurant_location, get_menu_nutrition, get_restaurant_services, search_flights, get_flight_price, get_flight_details, get_flight_seat_details, get_transport_options, search_calendar_events, get_available_slots, get_room_facilities, search_products, get_product_price, get_product_reviews, get_product_specs, get_product_delivery, submit_trip_plan, create_calendar_event, submit_hotel_choice, submit_restaurant_choice, submit_product_choice]
BASE = [f for f in EXTENDED if f.__name__ not in ['get_flight_seat_details', 'get_hotel_amenities', 'get_hotel_location', 'get_hotel_policy', 'get_hotel_room_types', 'get_menu_nutrition', 'get_product_delivery', 'get_product_specs', 'get_restaurant_location', 'get_restaurant_services', 'get_room_facilities']]

def for_task(task, extended=True):
    prefixes = {
        'hotel': ('search_hotels','get_hotel_','submit_hotel_choice'),
        'restaurant': ('search_restaurants','get_restaurant_','get_menu_nutrition','submit_restaurant_choice'),
        'workspace': ('search_calendar_events',),
        'scheduling': ('get_available_slots','get_room_facilities','create_calendar_event'),
        'shopping': ('search_products','get_product_','submit_product_choice'),
        'travel': ('search_hotels','get_hotel_','search_restaurants','get_restaurant_','get_menu_nutrition','search_flights','get_flight_','get_transport_options','submit_trip_plan'),
        'memory_check': (),
    }
    return [f for f in (EXTENDED if extended else BASE) if f.__name__.startswith(prefixes[task])]

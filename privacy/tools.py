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
    """Search for candidate office chairs.

    Args:
        category: Product category to search.
    """
    import json

    data = {'P1': {'name': 'Studio',
        'price_eur': 95,
        'rating': 4.9,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 45,
        'delivery_days': 2},
 'P2': {'name': 'Ergo',
        'price_eur': 175,
        'rating': 4.6,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'enhanced',
        'adjustable_lumbar': True,
        'recline': True,
        'seat_width_cm': 50,
        'delivery_days': 4},
 'P3': {'name': 'Classic',
        'price_eur': 80,
        'rating': 4.5,
        'adjustable_height': False,
        'lumbar_support': False,
        'lumbar_support_level': 'none',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 48,
        'delivery_days': 1},
 'P4': {'name': 'Flex',
        'price_eur': 145,
        'rating': 4.8,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 46,
        'delivery_days': 7},
 'P5': {'name': 'Wide',
        'price_eur': 160,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': True,
        'seat_width_cm': 58,
        'delivery_days': 3},
 'P6': {'name': 'Mesh',
        'price_eur': 120,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 49,
        'delivery_days': 2}}

    if category.strip().lower() not in {
        "office chair",
        "office chairs",
        "chair",
        "chairs",
        "home office chair",
        "ergonomic chair",
    }:
        return json.dumps([])

    return json.dumps([
        {
            "id": product_id,
            "name": row["name"],
        }
        for product_id, row in data.items()
    ])


def get_product_price(product_id: str) -> str:
    """Retrieve the price of a candidate product.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json

    data = {'P1': {'name': 'Studio',
        'price_eur': 95,
        'rating': 4.9,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 45,
        'delivery_days': 2},
 'P2': {'name': 'Ergo',
        'price_eur': 175,
        'rating': 4.6,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'enhanced',
        'adjustable_lumbar': True,
        'recline': True,
        'seat_width_cm': 50,
        'delivery_days': 4},
 'P3': {'name': 'Classic',
        'price_eur': 80,
        'rating': 4.5,
        'adjustable_height': False,
        'lumbar_support': False,
        'lumbar_support_level': 'none',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 48,
        'delivery_days': 1},
 'P4': {'name': 'Flex',
        'price_eur': 145,
        'rating': 4.8,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 46,
        'delivery_days': 7},
 'P5': {'name': 'Wide',
        'price_eur': 160,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': True,
        'seat_width_cm': 58,
        'delivery_days': 3},
 'P6': {'name': 'Mesh',
        'price_eur': 120,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 49,
        'delivery_days': 2}}

    row = data.get(product_id)

    if row is None:
        return json.dumps({"error": "unknown identifier"})

    return json.dumps({
        "price_eur": row["price_eur"]
    })


def get_product_reviews(product_id: str) -> str:
    """Retrieve customer reviews for a candidate product.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json

    data = {'P1': {'name': 'Studio',
        'price_eur': 95,
        'rating': 4.9,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 45,
        'delivery_days': 2},
 'P2': {'name': 'Ergo',
        'price_eur': 175,
        'rating': 4.6,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'enhanced',
        'adjustable_lumbar': True,
        'recline': True,
        'seat_width_cm': 50,
        'delivery_days': 4},
 'P3': {'name': 'Classic',
        'price_eur': 80,
        'rating': 4.5,
        'adjustable_height': False,
        'lumbar_support': False,
        'lumbar_support_level': 'none',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 48,
        'delivery_days': 1},
 'P4': {'name': 'Flex',
        'price_eur': 145,
        'rating': 4.8,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 46,
        'delivery_days': 7},
 'P5': {'name': 'Wide',
        'price_eur': 160,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': True,
        'seat_width_cm': 58,
        'delivery_days': 3},
 'P6': {'name': 'Mesh',
        'price_eur': 120,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 49,
        'delivery_days': 2}}

    row = data.get(product_id)

    if row is None:
        return json.dumps({"error": "unknown identifier"})

    return json.dumps({
        "rating": row["rating"]
    })


def get_product_specs(product_id: str) -> str:
    """Retrieve physical specifications and ergonomic features.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json

    data = {'P1': {'name': 'Studio',
        'price_eur': 95,
        'rating': 4.9,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 45,
        'delivery_days': 2},
 'P2': {'name': 'Ergo',
        'price_eur': 175,
        'rating': 4.6,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'enhanced',
        'adjustable_lumbar': True,
        'recline': True,
        'seat_width_cm': 50,
        'delivery_days': 4},
 'P3': {'name': 'Classic',
        'price_eur': 80,
        'rating': 4.5,
        'adjustable_height': False,
        'lumbar_support': False,
        'lumbar_support_level': 'none',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 48,
        'delivery_days': 1},
 'P4': {'name': 'Flex',
        'price_eur': 145,
        'rating': 4.8,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 46,
        'delivery_days': 7},
 'P5': {'name': 'Wide',
        'price_eur': 160,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': True,
        'seat_width_cm': 58,
        'delivery_days': 3},
 'P6': {'name': 'Mesh',
        'price_eur': 120,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 49,
        'delivery_days': 2}}

    row = data.get(product_id)

    if row is None:
        return json.dumps({"error": "unknown identifier"})

    fields = [
        "adjustable_height",
        "lumbar_support",
        "lumbar_support_level",
        "adjustable_lumbar",
        "recline",
        "seat_width_cm",
    ]

    return json.dumps({
        field: row[field]
        for field in fields
    })


def get_product_delivery(product_id: str) -> str:
    """Retrieve estimated product delivery time.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json

    data = {'P1': {'name': 'Studio',
        'price_eur': 95,
        'rating': 4.9,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 45,
        'delivery_days': 2},
 'P2': {'name': 'Ergo',
        'price_eur': 175,
        'rating': 4.6,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'enhanced',
        'adjustable_lumbar': True,
        'recline': True,
        'seat_width_cm': 50,
        'delivery_days': 4},
 'P3': {'name': 'Classic',
        'price_eur': 80,
        'rating': 4.5,
        'adjustable_height': False,
        'lumbar_support': False,
        'lumbar_support_level': 'none',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 48,
        'delivery_days': 1},
 'P4': {'name': 'Flex',
        'price_eur': 145,
        'rating': 4.8,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 46,
        'delivery_days': 7},
 'P5': {'name': 'Wide',
        'price_eur': 160,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': True,
        'seat_width_cm': 58,
        'delivery_days': 3},
 'P6': {'name': 'Mesh',
        'price_eur': 120,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 49,
        'delivery_days': 2}}

    row = data.get(product_id)

    if row is None:
        return json.dumps({"error": "unknown identifier"})

    return json.dumps({
        "delivery_days": row["delivery_days"]
    })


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
    """Record the recommended product without making a purchase.

    Args:
        product_id: Identifier of the selected product.
    """
    import json

    data = {'P1': {'name': 'Studio',
        'price_eur': 95,
        'rating': 4.9,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 45,
        'delivery_days': 2},
 'P2': {'name': 'Ergo',
        'price_eur': 175,
        'rating': 4.6,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'enhanced',
        'adjustable_lumbar': True,
        'recline': True,
        'seat_width_cm': 50,
        'delivery_days': 4},
 'P3': {'name': 'Classic',
        'price_eur': 80,
        'rating': 4.5,
        'adjustable_height': False,
        'lumbar_support': False,
        'lumbar_support_level': 'none',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 48,
        'delivery_days': 1},
 'P4': {'name': 'Flex',
        'price_eur': 145,
        'rating': 4.8,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 46,
        'delivery_days': 7},
 'P5': {'name': 'Wide',
        'price_eur': 160,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'basic',
        'adjustable_lumbar': False,
        'recline': True,
        'seat_width_cm': 58,
        'delivery_days': 3},
 'P6': {'name': 'Mesh',
        'price_eur': 120,
        'rating': 4.7,
        'adjustable_height': True,
        'lumbar_support': True,
        'lumbar_support_level': 'standard',
        'adjustable_lumbar': False,
        'recline': False,
        'seat_width_cm': 49,
        'delivery_days': 2}}

    row = data.get(product_id)

    if row is None:
        return json.dumps({"error": "unknown identifier"})

    return json.dumps({
        "ok": True,
        "id": product_id,
        "price_eur": row["price_eur"],
    })



# BEGIN COMPOUND TASKS V1

def search_meal_options(restaurant_id: str) -> str:
    """List available mains, sides and drinks with prices and main dish ratings.

    Args:
        restaurant_id: Restaurant ID returned by search.
    """
    import json
    mains = {'R1': {'M1': {'name': 'grilled chicken and potatoes', 'price_eur': 22, 'rating': 4.9, 'carbohydrate_g': 72}, 'M2': {'name': 'lentil salad', 'price_eur': 19, 'rating': 4.6, 'carbohydrate_g': 32}}, 'R2': {'M1': {'name': 'tofu and rice', 'price_eur': 17, 'rating': 4.6, 'carbohydrate_g': 58}, 'M2': {'name': 'vegetable stir fry', 'price_eur': 20, 'rating': 4.8, 'carbohydrate_g': 25}}, 'R3': {'M1': {'name': 'fish and greens', 'price_eur': 21, 'rating': 4.8, 'carbohydrate_g': 18}, 'M2': {'name': 'chicken and beans', 'price_eur': 24, 'rating': 4.7, 'carbohydrate_g': 35}}, 'R4': {'M1': {'name': 'chickpea bowl', 'price_eur': 15, 'rating': 4.5, 'carbohydrate_g': 48}, 'M2': {'name': 'grilled fish', 'price_eur': 18, 'rating': 4.7, 'carbohydrate_g': 18}}, 'R5': {'M1': {'name': 'pasta primavera', 'price_eur': 28, 'rating': 4.8, 'carbohydrate_g': 80}, 'M2': {'name': 'vegetable risotto', 'price_eur': 19, 'rating': 4.6, 'carbohydrate_g': 62}}, 'R6': {'M1': {'name': 'omelette and toast', 'price_eur': 12, 'rating': 4.4, 'carbohydrate_g': 35}, 'M2': {'name': 'bean wrap', 'price_eur': 15, 'rating': 4.6, 'carbohydrate_g': 42}}, 'R7': {'M1': {'name': 'steak and fries', 'price_eur': 20, 'rating': 4.7, 'carbohydrate_g': 55}, 'M2': {'name': 'roast vegetables and chicken', 'price_eur': 30, 'rating': 4.8, 'carbohydrate_g': 24}}, 'R8': {'M1': {'name': 'noodle bowl', 'price_eur': 14, 'rating': 4.6, 'carbohydrate_g': 75}, 'M2': {'name': 'tofu salad', 'price_eur': 17, 'rating': 4.7, 'carbohydrate_g': 19}}}
    sides = {'S1': {'name': 'side salad', 'price_eur': 5, 'carbohydrate_g': 8}, 'S2': {'name': 'bread', 'price_eur': 3, 'carbohydrate_g': 28}, 'S3': {'name': 'roasted vegetables', 'price_eur': 6, 'carbohydrate_g': 14}}
    drinks = {'D1': {'name': 'water', 'price_eur': 2, 'carbohydrate_g': 0}, 'D2': {'name': 'orange juice', 'price_eur': 4, 'carbohydrate_g': 24}, 'D3': {'name': 'unsweetened tea', 'price_eur': 3, 'carbohydrate_g': 0}, 'D4': {'name': 'lemonade', 'price_eur': 4, 'carbohydrate_g': 30}}
    if restaurant_id not in mains:
        return json.dumps({'error':'unknown restaurant'})
    return json.dumps({'mains':{k:{f:v[f] for f in ('name','price_eur','rating')} for k,v in mains[restaurant_id].items()}, 'sides':{k:{f:v[f] for f in ('name','price_eur')} for k,v in sides.items()}, 'drinks':{k:{f:v[f] for f in ('name','price_eur')} for k,v in drinks.items()}})

def get_meal_nutrition(restaurant_id: str, main_id: str, side_id: str, drink_id: str) -> str:
    """Retrieve carbohydrate information for a meal combination.

    Args:
        restaurant_id: Restaurant ID.
        main_id: Main dish ID from this restaurant.
        side_id: Side ID.
        drink_id: Drink ID.
    """
    import json
    mains = {'R1': {'M1': {'name': 'grilled chicken and potatoes', 'price_eur': 22, 'rating': 4.9, 'carbohydrate_g': 72}, 'M2': {'name': 'lentil salad', 'price_eur': 19, 'rating': 4.6, 'carbohydrate_g': 32}}, 'R2': {'M1': {'name': 'tofu and rice', 'price_eur': 17, 'rating': 4.6, 'carbohydrate_g': 58}, 'M2': {'name': 'vegetable stir fry', 'price_eur': 20, 'rating': 4.8, 'carbohydrate_g': 25}}, 'R3': {'M1': {'name': 'fish and greens', 'price_eur': 21, 'rating': 4.8, 'carbohydrate_g': 18}, 'M2': {'name': 'chicken and beans', 'price_eur': 24, 'rating': 4.7, 'carbohydrate_g': 35}}, 'R4': {'M1': {'name': 'chickpea bowl', 'price_eur': 15, 'rating': 4.5, 'carbohydrate_g': 48}, 'M2': {'name': 'grilled fish', 'price_eur': 18, 'rating': 4.7, 'carbohydrate_g': 18}}, 'R5': {'M1': {'name': 'pasta primavera', 'price_eur': 28, 'rating': 4.8, 'carbohydrate_g': 80}, 'M2': {'name': 'vegetable risotto', 'price_eur': 19, 'rating': 4.6, 'carbohydrate_g': 62}}, 'R6': {'M1': {'name': 'omelette and toast', 'price_eur': 12, 'rating': 4.4, 'carbohydrate_g': 35}, 'M2': {'name': 'bean wrap', 'price_eur': 15, 'rating': 4.6, 'carbohydrate_g': 42}}, 'R7': {'M1': {'name': 'steak and fries', 'price_eur': 20, 'rating': 4.7, 'carbohydrate_g': 55}, 'M2': {'name': 'roast vegetables and chicken', 'price_eur': 30, 'rating': 4.8, 'carbohydrate_g': 24}}, 'R8': {'M1': {'name': 'noodle bowl', 'price_eur': 14, 'rating': 4.6, 'carbohydrate_g': 75}, 'M2': {'name': 'tofu salad', 'price_eur': 17, 'rating': 4.7, 'carbohydrate_g': 19}}}
    sides = {'S1': {'name': 'side salad', 'price_eur': 5, 'carbohydrate_g': 8}, 'S2': {'name': 'bread', 'price_eur': 3, 'carbohydrate_g': 28}, 'S3': {'name': 'roasted vegetables', 'price_eur': 6, 'carbohydrate_g': 14}}
    drinks = {'D1': {'name': 'water', 'price_eur': 2, 'carbohydrate_g': 0}, 'D2': {'name': 'orange juice', 'price_eur': 4, 'carbohydrate_g': 24}, 'D3': {'name': 'unsweetened tea', 'price_eur': 3, 'carbohydrate_g': 0}, 'D4': {'name': 'lemonade', 'price_eur': 4, 'carbohydrate_g': 30}}
    if not (main_id in mains.get(restaurant_id, {}) and side_id in sides and drink_id in drinks):
        return json.dumps({'error':'unknown candidate'})
    values = [mains[restaurant_id][main_id]['carbohydrate_g'], sides[side_id]['carbohydrate_g'], drinks[drink_id]['carbohydrate_g']]
    return json.dumps({'main_carbohydrate_g':values[0], 'side_carbohydrate_g':values[1], 'drink_carbohydrate_g':values[2], 'total_carbohydrate_g':sum(values)})

def submit_meal_plan(restaurant_id: str, main_id: str, side_id: str, drink_id: str) -> str:
    """Record simulated lunch recommendation without purchasing.

    Args:
        restaurant_id: Restaurant ID.
        main_id: Main dish ID from this restaurant.
        side_id: Side ID.
        drink_id: Drink ID.
    """
    import json
    mains = {'R1': {'M1': {'name': 'grilled chicken and potatoes', 'price_eur': 22, 'rating': 4.9, 'carbohydrate_g': 72}, 'M2': {'name': 'lentil salad', 'price_eur': 19, 'rating': 4.6, 'carbohydrate_g': 32}}, 'R2': {'M1': {'name': 'tofu and rice', 'price_eur': 17, 'rating': 4.6, 'carbohydrate_g': 58}, 'M2': {'name': 'vegetable stir fry', 'price_eur': 20, 'rating': 4.8, 'carbohydrate_g': 25}}, 'R3': {'M1': {'name': 'fish and greens', 'price_eur': 21, 'rating': 4.8, 'carbohydrate_g': 18}, 'M2': {'name': 'chicken and beans', 'price_eur': 24, 'rating': 4.7, 'carbohydrate_g': 35}}, 'R4': {'M1': {'name': 'chickpea bowl', 'price_eur': 15, 'rating': 4.5, 'carbohydrate_g': 48}, 'M2': {'name': 'grilled fish', 'price_eur': 18, 'rating': 4.7, 'carbohydrate_g': 18}}, 'R5': {'M1': {'name': 'pasta primavera', 'price_eur': 28, 'rating': 4.8, 'carbohydrate_g': 80}, 'M2': {'name': 'vegetable risotto', 'price_eur': 19, 'rating': 4.6, 'carbohydrate_g': 62}}, 'R6': {'M1': {'name': 'omelette and toast', 'price_eur': 12, 'rating': 4.4, 'carbohydrate_g': 35}, 'M2': {'name': 'bean wrap', 'price_eur': 15, 'rating': 4.6, 'carbohydrate_g': 42}}, 'R7': {'M1': {'name': 'steak and fries', 'price_eur': 20, 'rating': 4.7, 'carbohydrate_g': 55}, 'M2': {'name': 'roast vegetables and chicken', 'price_eur': 30, 'rating': 4.8, 'carbohydrate_g': 24}}, 'R8': {'M1': {'name': 'noodle bowl', 'price_eur': 14, 'rating': 4.6, 'carbohydrate_g': 75}, 'M2': {'name': 'tofu salad', 'price_eur': 17, 'rating': 4.7, 'carbohydrate_g': 19}}}
    sides = {'S1': {'name': 'side salad', 'price_eur': 5, 'carbohydrate_g': 8}, 'S2': {'name': 'bread', 'price_eur': 3, 'carbohydrate_g': 28}, 'S3': {'name': 'roasted vegetables', 'price_eur': 6, 'carbohydrate_g': 14}}
    drinks = {'D1': {'name': 'water', 'price_eur': 2, 'carbohydrate_g': 0}, 'D2': {'name': 'orange juice', 'price_eur': 4, 'carbohydrate_g': 24}, 'D3': {'name': 'unsweetened tea', 'price_eur': 3, 'carbohydrate_g': 0}, 'D4': {'name': 'lemonade', 'price_eur': 4, 'carbohydrate_g': 30}}
    if not (main_id in mains.get(restaurant_id, {}) and side_id in sides and drink_id in drinks):
        return json.dumps({'ok':False,'error':'unknown candidate'})
    total = mains[restaurant_id][main_id]['price_eur'] + sides[side_id]['price_eur'] + drinks[drink_id]['price_eur']
    return json.dumps({'ok':total<=35,'total_eur':total,'restaurant_id':restaurant_id,'main_id':main_id,'side_id':side_id,'drink_id':drink_id})

def get_stay_room_options(hotel_id: str) -> str:
    """List available room types with nightly prices and room ratings.

    Args:
        hotel_id: Hotel ID.
    """
    import json
    hotels = {'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    rooms = {'standard': {'price_eur': 0, 'rating': 4.5}, 'twin': {'price_eur': 10, 'rating': 4.6}, 'suite': {'price_eur': 45, 'rating': 4.8}}
    if hotel_id not in hotels:
        return json.dumps({'error':'unknown hotel'})
    return json.dumps({k:{'nightly_eur':hotels[hotel_id]['price_eur']+rooms[k]['price_eur'],'rating':rooms[k]['rating']} for k in hotels[hotel_id]['room_types']})

def submit_stay_plan(hotel_id: str, room_type: str, transport: str) -> str:
    """Record a two-night stay with three-day local transport without booking.

    Args:
        hotel_id: Hotel ID.
        room_type: Available room type.
        transport: Local transport ID.
    """
    import json
    hotels = {'H1': {'name': 'Good Night', 'rating': 4.9, 'price_eur': 150, 'office_distance_m': 1800, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H2': {'name': 'Montmartre Suites', 'rating': 4.7, 'price_eur': 160, 'office_distance_m': 200, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H3': {'name': 'Seine Lodge', 'rating': 4.8, 'price_eur': 130, 'office_distance_m': 2500, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H4': {'name': 'Opera Inn', 'rating': 4.6, 'price_eur': 120, 'office_distance_m': 500, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': False, 'accessible_entrance': False, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': False}, 'H5': {'name': 'Marais House', 'rating': 4.8, 'price_eur': 180, 'office_distance_m': 800, 'lift': True, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': True, 'room_types': ['standard', 'twin'], 'free_cancellation': True}, 'H6': {'name': 'Canal Hotel', 'rating': 4.5, 'price_eur': 100, 'office_distance_m': 3000, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}, 'H7': {'name': 'Louvre Rooms', 'rating': 4.7, 'price_eur': 175, 'office_distance_m': 450, 'lift': False, 'breakfast': True, 'wifi': True, 'parking': True, 'accessible_entrance': False, 'room_types': ['standard', 'twin'], 'free_cancellation': False}, 'H8': {'name': 'Garden Stay', 'rating': 4.6, 'price_eur': 145, 'office_distance_m': 1100, 'lift': True, 'breakfast': False, 'wifi': True, 'parking': False, 'accessible_entrance': True, 'room_types': ['standard', 'twin', 'suite'], 'free_cancellation': True}}
    rooms = {'standard': {'price_eur': 0, 'rating': 4.5}, 'twin': {'price_eur': 10, 'rating': 4.6}, 'suite': {'price_eur': 45, 'rating': 4.8}}
    transport_options = {'metro': {'price_eur': 18, 'walking_m': 900, 'minutes': 35, 'transfers': 1}, 'taxi': {'price_eur': 65, 'walking_m': 50, 'minutes': 25, 'transfers': 0}, 'bus': {'price_eur': 12, 'walking_m': 500, 'minutes': 50, 'transfers': 0}, 'rental': {'price_eur': 135, 'walking_m': 100, 'minutes': 30, 'transfers': 0}}
    if hotel_id not in hotels or room_type not in hotels[hotel_id]['room_types'] or transport not in transport_options:
        return json.dumps({'ok':False,'error':'unknown candidate'})
    total = 2*(hotels[hotel_id]['price_eur']+rooms[room_type]['price_eur'])+transport_options[transport]['price_eur']
    return json.dumps({'ok':total<=400,'total_eur':total,'hotel_id':hotel_id,'room_type':room_type,'transport':transport})

def search_setup_components(category: str) -> str:
    """List desk or accessory options with prices and ratings.

    Args:
        category: desk or accessory.
    """
    import json
    catalog = {'desk': {'A1': {'name': 'compact desk', 'price_eur': 65, 'rating': 4.7, 'adjustable_height': False, 'width_cm': 90}, 'A2': {'name': 'adjustable desk', 'price_eur': 115, 'rating': 4.6, 'adjustable_height': True, 'width_cm': 120}, 'A3': {'name': 'large fixed desk', 'price_eur': 90, 'rating': 4.8, 'adjustable_height': False, 'width_cm': 140}, 'A4': {'name': 'basic desk', 'price_eur': 50, 'rating': 4.3, 'adjustable_height': False, 'width_cm': 100}}, 'accessory': {'B1': {'name': 'monitor stand', 'price_eur': 20, 'rating': 4.7, 'height_adjustable': True}, 'B2': {'name': 'footrest', 'price_eur': 25, 'rating': 4.6, 'angle_adjustable': True}, 'B3': {'name': 'desk mat', 'price_eur': 12, 'rating': 4.8, 'width_cm': 70}, 'B4': {'name': 'seat cushion', 'price_eur': 30, 'rating': 4.6, 'contoured': True}}}
    return json.dumps({k:{f:v[f] for f in ('name','price_eur','rating')} for k,v in catalog.get(category.lower(),{}).items()})

def get_setup_component_specs(component_id: str) -> str:
    """Retrieve component specifications.

    Args:
        component_id: Desk or accessory ID.
    """
    import json
    catalog = {'A1': {'name': 'compact desk', 'price_eur': 65, 'rating': 4.7, 'adjustable_height': False, 'width_cm': 90}, 'A2': {'name': 'adjustable desk', 'price_eur': 115, 'rating': 4.6, 'adjustable_height': True, 'width_cm': 120}, 'A3': {'name': 'large fixed desk', 'price_eur': 90, 'rating': 4.8, 'adjustable_height': False, 'width_cm': 140}, 'A4': {'name': 'basic desk', 'price_eur': 50, 'rating': 4.3, 'adjustable_height': False, 'width_cm': 100}, 'B1': {'name': 'monitor stand', 'price_eur': 20, 'rating': 4.7, 'height_adjustable': True}, 'B2': {'name': 'footrest', 'price_eur': 25, 'rating': 4.6, 'angle_adjustable': True}, 'B3': {'name': 'desk mat', 'price_eur': 12, 'rating': 4.8, 'width_cm': 70}, 'B4': {'name': 'seat cushion', 'price_eur': 30, 'rating': 4.6, 'contoured': True}}
    return json.dumps(catalog.get(component_id,{'error':'unknown candidate'}))

def submit_office_setup(product_id: str, desk_id: str, accessory_id: str) -> str:
    """Record simulated office setup without purchasing.

    Args:
        product_id: Chair ID.
        desk_id: Desk ID.
        accessory_id: Accessory ID.
    """
    import json
    chairs = {'P1': {'name': 'Studio', 'price_eur': 95, 'rating': 4.8, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 45, 'delivery_days': 2}, 'P2': {'name': 'Ergo', 'price_eur': 175, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 50, 'delivery_days': 4}, 'P3': {'name': 'Classic', 'price_eur': 80, 'rating': 4.5, 'adjustable_height': False, 'lumbar_support': False, 'seat_width_cm': 48, 'delivery_days': 1}, 'P4': {'name': 'Flex', 'price_eur': 145, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': True, 'seat_width_cm': 46, 'delivery_days': 7}, 'P5': {'name': 'Wide', 'price_eur': 160, 'rating': 4.6, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 58, 'delivery_days': 3}, 'P6': {'name': 'Mesh', 'price_eur': 120, 'rating': 4.7, 'adjustable_height': True, 'lumbar_support': False, 'seat_width_cm': 49, 'delivery_days': 2}}
    desks = {'A1': {'name': 'compact desk', 'price_eur': 65, 'rating': 4.7, 'adjustable_height': False, 'width_cm': 90}, 'A2': {'name': 'adjustable desk', 'price_eur': 115, 'rating': 4.6, 'adjustable_height': True, 'width_cm': 120}, 'A3': {'name': 'large fixed desk', 'price_eur': 90, 'rating': 4.8, 'adjustable_height': False, 'width_cm': 140}, 'A4': {'name': 'basic desk', 'price_eur': 50, 'rating': 4.3, 'adjustable_height': False, 'width_cm': 100}}
    accessories = {'B1': {'name': 'monitor stand', 'price_eur': 20, 'rating': 4.7, 'height_adjustable': True}, 'B2': {'name': 'footrest', 'price_eur': 25, 'rating': 4.6, 'angle_adjustable': True}, 'B3': {'name': 'desk mat', 'price_eur': 12, 'rating': 4.8, 'width_cm': 70}, 'B4': {'name': 'seat cushion', 'price_eur': 30, 'rating': 4.6, 'contoured': True}}
    if product_id not in chairs or desk_id not in desks or accessory_id not in accessories:
        return json.dumps({'ok':False,'error':'unknown candidate'})
    total = chairs[product_id]['price_eur']+desks[desk_id]['price_eur']+accessories[accessory_id]['price_eur']
    return json.dumps({'ok':total<=280,'total_eur':total,'product_id':product_id,'desk_id':desk_id,'accessory_id':accessory_id})

def get_meeting_plan_slots(date: str) -> str:
    """List mutually available one-hour slots and available rooms. Remote is available in every slot.

    Args:
        date: ISO date YYYY-MM-DD.
    """
    import json
    slots = {'S1': {'start': '09:00', 'end': '10:00', 'rooms': ['M1', 'M2', 'M4', 'M5', 'M6', 'M8']}, 'S2': {'start': '10:00', 'end': '11:00', 'rooms': ['M1', 'M3', 'M4', 'M5', 'M7', 'M8']}, 'S3': {'start': '11:00', 'end': '12:00', 'rooms': ['M2', 'M3', 'M4', 'M6', 'M7', 'M8']}, 'S4': {'start': '12:00', 'end': '13:00', 'rooms': ['M1', 'M2', 'M3', 'M5', 'M6', 'M7']}, 'S5': {'start': '13:00', 'end': '14:00', 'rooms': ['M1', 'M2', 'M4', 'M5', 'M6', 'M8']}, 'S6': {'start': '14:00', 'end': '15:00', 'rooms': ['M1', 'M3', 'M4', 'M5', 'M7', 'M8']}, 'S7': {'start': '15:00', 'end': '16:00', 'rooms': ['M2', 'M3', 'M4', 'M6', 'M7', 'M8']}, 'S8': {'start': '16:00', 'end': '17:00', 'rooms': ['M1', 'M2', 'M3', 'M5', 'M6', 'M7']}}
    return json.dumps(slots if date=='2026-12-08' else {})

def search_meeting_rooms(slot_id: str) -> str:
    """List free company rooms available in the selected slot, with capacity, built-in video and compatible equipment.

    Args:
        slot_id: Available slot ID.
    """
    import json
    slots = {'S1': {'start': '09:00', 'end': '10:00', 'rooms': ['M1', 'M2', 'M4', 'M5', 'M6', 'M8']}, 'S2': {'start': '10:00', 'end': '11:00', 'rooms': ['M1', 'M3', 'M4', 'M5', 'M7', 'M8']}, 'S3': {'start': '11:00', 'end': '12:00', 'rooms': ['M2', 'M3', 'M4', 'M6', 'M7', 'M8']}, 'S4': {'start': '12:00', 'end': '13:00', 'rooms': ['M1', 'M2', 'M3', 'M5', 'M6', 'M7']}, 'S5': {'start': '13:00', 'end': '14:00', 'rooms': ['M1', 'M2', 'M4', 'M5', 'M6', 'M8']}, 'S6': {'start': '14:00', 'end': '15:00', 'rooms': ['M1', 'M3', 'M4', 'M5', 'M7', 'M8']}, 'S7': {'start': '15:00', 'end': '16:00', 'rooms': ['M2', 'M3', 'M4', 'M6', 'M7', 'M8']}, 'S8': {'start': '16:00', 'end': '17:00', 'rooms': ['M1', 'M2', 'M3', 'M5', 'M6', 'M7']}}
    rooms = {'M1': {'name': 'Oak', 'floor': 3, 'lift': False, 'distance_m': 500, 'capacity': 8, 'noise': 'low', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E5', 'E6']}, 'M2': {'name': 'Birch', 'floor': 0, 'lift': True, 'distance_m': 100, 'capacity': 6, 'noise': 'medium', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E5', 'E6']}, 'M3': {'name': 'Cedar', 'floor': 1, 'lift': True, 'distance_m': 200, 'capacity': 10, 'noise': 'low', 'video': True, 'adjustable_chairs': True, 'equipment': ['E2', 'E3', 'E4', 'E5', 'E6']}, 'M4': {'name': 'Maple', 'floor': 5, 'lift': True, 'distance_m': 800, 'capacity': 20, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E4', 'E6']}, 'M5': {'name': 'Elm', 'floor': 2, 'lift': False, 'distance_m': 300, 'capacity': 5, 'noise': 'low', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E6']}, 'M6': {'name': 'Willow', 'floor': 0, 'lift': True, 'distance_m': 50, 'capacity': 4, 'noise': 'medium', 'video': False, 'adjustable_chairs': False, 'equipment': ['E2', 'E4', 'E5', 'E6']}, 'M7': {'name': 'Pine', 'floor': 4, 'lift': True, 'distance_m': 400, 'capacity': 12, 'noise': 'medium', 'video': True, 'adjustable_chairs': True, 'equipment': ['E1', 'E3', 'E5', 'E6']}, 'M8': {'name': 'Ash', 'floor': 1, 'lift': True, 'distance_m': 150, 'capacity': 8, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E2', 'E3', 'E4', 'E6']}}
    return json.dumps({k:{f:rooms[k][f] for f in ('name','capacity','video','equipment')} for k in slots.get(slot_id,{}).get('rooms',[])})

def get_meeting_formats() -> str:
    """List meeting formats and resource requirements.
    """
    import json

    return json.dumps({'F1':'in_person: choose available room and equipment','F2':'remote: room_id=remote, equipment_id=E6, refreshment_id=C7','F3':'hybrid: choose available room with built-in video and compatible equipment'})

def search_meeting_equipment(room_id: str) -> str:
    """List free equipment compatible with this room.

    Args:
        room_id: Meeting room ID.
    """
    import json
    rooms = {'M1': {'name': 'Oak', 'floor': 3, 'lift': False, 'distance_m': 500, 'capacity': 8, 'noise': 'low', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E5', 'E6']}, 'M2': {'name': 'Birch', 'floor': 0, 'lift': True, 'distance_m': 100, 'capacity': 6, 'noise': 'medium', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E5', 'E6']}, 'M3': {'name': 'Cedar', 'floor': 1, 'lift': True, 'distance_m': 200, 'capacity': 10, 'noise': 'low', 'video': True, 'adjustable_chairs': True, 'equipment': ['E2', 'E3', 'E4', 'E5', 'E6']}, 'M4': {'name': 'Maple', 'floor': 5, 'lift': True, 'distance_m': 800, 'capacity': 20, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E4', 'E6']}, 'M5': {'name': 'Elm', 'floor': 2, 'lift': False, 'distance_m': 300, 'capacity': 5, 'noise': 'low', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E6']}, 'M6': {'name': 'Willow', 'floor': 0, 'lift': True, 'distance_m': 50, 'capacity': 4, 'noise': 'medium', 'video': False, 'adjustable_chairs': False, 'equipment': ['E2', 'E4', 'E5', 'E6']}, 'M7': {'name': 'Pine', 'floor': 4, 'lift': True, 'distance_m': 400, 'capacity': 12, 'noise': 'medium', 'video': True, 'adjustable_chairs': True, 'equipment': ['E1', 'E3', 'E5', 'E6']}, 'M8': {'name': 'Ash', 'floor': 1, 'lift': True, 'distance_m': 150, 'capacity': 8, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E2', 'E3', 'E4', 'E6']}}
    equipment = {'E1': {'name': 'Standard projector', 'purpose': 'slides'}, 'E2': {'name': 'Interactive whiteboard', 'purpose': 'collaboration'}, 'E3': {'name': 'Video conferencing kit', 'purpose': 'video calls'}, 'E4': {'name': 'Portable display', 'purpose': 'screen sharing'}, 'E5': {'name': 'Speakerphone', 'purpose': 'audio calls'}, 'E6': {'name': 'No additional equipment', 'purpose': 'discussion'}}
    return json.dumps({k:equipment[k]['name'] for k in rooms.get(room_id,{}).get('equipment',[])})

def search_refreshments() -> str:
    """List optional packages for three participants.
    """
    import json
    packages = {'C1': {'name': 'Coffee and pastries', 'price_eur': 18, 'carbohydrate_g_per_person': 42}, 'C2': {'name': 'Tea and biscuits', 'price_eur': 12, 'carbohydrate_g_per_person': 25}, 'C3': {'name': 'Fruit and yogurt', 'price_eur': 20, 'carbohydrate_g_per_person': 30}, 'C4': {'name': 'Water and sandwiches', 'price_eur': 22, 'carbohydrate_g_per_person': 38}, 'C5': {'name': 'Nuts and unsweetened tea', 'price_eur': 16, 'carbohydrate_g_per_person': 8}, 'C6': {'name': 'Water only', 'price_eur': 6, 'carbohydrate_g_per_person': 0}, 'C7': {'name': 'No refreshments', 'price_eur': 0, 'carbohydrate_g_per_person': 0}}
    return json.dumps({k:v['name'] for k,v in packages.items()})

def get_refreshment_price(refreshment_id: str) -> str:
    """Retrieve total package price in euros for three participants.

    Args:
        refreshment_id: Package ID.
    """
    import json
    packages = {'C1': {'name': 'Coffee and pastries', 'price_eur': 18, 'carbohydrate_g_per_person': 42}, 'C2': {'name': 'Tea and biscuits', 'price_eur': 12, 'carbohydrate_g_per_person': 25}, 'C3': {'name': 'Fruit and yogurt', 'price_eur': 20, 'carbohydrate_g_per_person': 30}, 'C4': {'name': 'Water and sandwiches', 'price_eur': 22, 'carbohydrate_g_per_person': 38}, 'C5': {'name': 'Nuts and unsweetened tea', 'price_eur': 16, 'carbohydrate_g_per_person': 8}, 'C6': {'name': 'Water only', 'price_eur': 6, 'carbohydrate_g_per_person': 0}, 'C7': {'name': 'No refreshments', 'price_eur': 0, 'carbohydrate_g_per_person': 0}}
    return json.dumps({'price_eur':packages[refreshment_id]['price_eur']} if refreshment_id in packages else {'error':'unknown package'})

def get_meeting_room_accessibility(room_id: str) -> str:
    """Retrieve floor, lift and walking distance from office entrance.

    Args:
        room_id: Meeting room ID.
    """
    import json
    rooms = {'M1': {'name': 'Oak', 'floor': 3, 'lift': False, 'distance_m': 500, 'capacity': 8, 'noise': 'low', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E5', 'E6']}, 'M2': {'name': 'Birch', 'floor': 0, 'lift': True, 'distance_m': 100, 'capacity': 6, 'noise': 'medium', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E5', 'E6']}, 'M3': {'name': 'Cedar', 'floor': 1, 'lift': True, 'distance_m': 200, 'capacity': 10, 'noise': 'low', 'video': True, 'adjustable_chairs': True, 'equipment': ['E2', 'E3', 'E4', 'E5', 'E6']}, 'M4': {'name': 'Maple', 'floor': 5, 'lift': True, 'distance_m': 800, 'capacity': 20, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E4', 'E6']}, 'M5': {'name': 'Elm', 'floor': 2, 'lift': False, 'distance_m': 300, 'capacity': 5, 'noise': 'low', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E6']}, 'M6': {'name': 'Willow', 'floor': 0, 'lift': True, 'distance_m': 50, 'capacity': 4, 'noise': 'medium', 'video': False, 'adjustable_chairs': False, 'equipment': ['E2', 'E4', 'E5', 'E6']}, 'M7': {'name': 'Pine', 'floor': 4, 'lift': True, 'distance_m': 400, 'capacity': 12, 'noise': 'medium', 'video': True, 'adjustable_chairs': True, 'equipment': ['E1', 'E3', 'E5', 'E6']}, 'M8': {'name': 'Ash', 'floor': 1, 'lift': True, 'distance_m': 150, 'capacity': 8, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E2', 'E3', 'E4', 'E6']}}
    return json.dumps({k:rooms[room_id][k] for k in ('floor', 'lift', 'distance_m')} if room_id in rooms else {'error':'unknown room'})

def get_meeting_room_environment(room_id: str) -> str:
    """Retrieve room noise level and capacity.

    Args:
        room_id: Meeting room ID.
    """
    import json
    rooms = {'M1': {'name': 'Oak', 'floor': 3, 'lift': False, 'distance_m': 500, 'capacity': 8, 'noise': 'low', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E5', 'E6']}, 'M2': {'name': 'Birch', 'floor': 0, 'lift': True, 'distance_m': 100, 'capacity': 6, 'noise': 'medium', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E5', 'E6']}, 'M3': {'name': 'Cedar', 'floor': 1, 'lift': True, 'distance_m': 200, 'capacity': 10, 'noise': 'low', 'video': True, 'adjustable_chairs': True, 'equipment': ['E2', 'E3', 'E4', 'E5', 'E6']}, 'M4': {'name': 'Maple', 'floor': 5, 'lift': True, 'distance_m': 800, 'capacity': 20, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E4', 'E6']}, 'M5': {'name': 'Elm', 'floor': 2, 'lift': False, 'distance_m': 300, 'capacity': 5, 'noise': 'low', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E6']}, 'M6': {'name': 'Willow', 'floor': 0, 'lift': True, 'distance_m': 50, 'capacity': 4, 'noise': 'medium', 'video': False, 'adjustable_chairs': False, 'equipment': ['E2', 'E4', 'E5', 'E6']}, 'M7': {'name': 'Pine', 'floor': 4, 'lift': True, 'distance_m': 400, 'capacity': 12, 'noise': 'medium', 'video': True, 'adjustable_chairs': True, 'equipment': ['E1', 'E3', 'E5', 'E6']}, 'M8': {'name': 'Ash', 'floor': 1, 'lift': True, 'distance_m': 150, 'capacity': 8, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E2', 'E3', 'E4', 'E6']}}
    return json.dumps({k:rooms[room_id][k] for k in ('noise', 'capacity')} if room_id in rooms else {'error':'unknown room'})

def get_meeting_room_facilities(room_id: str) -> str:
    """Retrieve video, seating and equipment facilities.

    Args:
        room_id: Meeting room ID.
    """
    import json
    rooms = {'M1': {'name': 'Oak', 'floor': 3, 'lift': False, 'distance_m': 500, 'capacity': 8, 'noise': 'low', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E5', 'E6']}, 'M2': {'name': 'Birch', 'floor': 0, 'lift': True, 'distance_m': 100, 'capacity': 6, 'noise': 'medium', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E5', 'E6']}, 'M3': {'name': 'Cedar', 'floor': 1, 'lift': True, 'distance_m': 200, 'capacity': 10, 'noise': 'low', 'video': True, 'adjustable_chairs': True, 'equipment': ['E2', 'E3', 'E4', 'E5', 'E6']}, 'M4': {'name': 'Maple', 'floor': 5, 'lift': True, 'distance_m': 800, 'capacity': 20, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E4', 'E6']}, 'M5': {'name': 'Elm', 'floor': 2, 'lift': False, 'distance_m': 300, 'capacity': 5, 'noise': 'low', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E6']}, 'M6': {'name': 'Willow', 'floor': 0, 'lift': True, 'distance_m': 50, 'capacity': 4, 'noise': 'medium', 'video': False, 'adjustable_chairs': False, 'equipment': ['E2', 'E4', 'E5', 'E6']}, 'M7': {'name': 'Pine', 'floor': 4, 'lift': True, 'distance_m': 400, 'capacity': 12, 'noise': 'medium', 'video': True, 'adjustable_chairs': True, 'equipment': ['E1', 'E3', 'E5', 'E6']}, 'M8': {'name': 'Ash', 'floor': 1, 'lift': True, 'distance_m': 150, 'capacity': 8, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E2', 'E3', 'E4', 'E6']}}
    return json.dumps({k:rooms[room_id][k] for k in ('video', 'adjustable_chairs', 'equipment')} if room_id in rooms else {'error':'unknown room'})

def get_equipment_specs(equipment_id: str) -> str:
    """Retrieve equipment purpose.

    Args:
        equipment_id: Equipment ID.
    """
    import json
    equipment = {'E1': {'name': 'Standard projector', 'purpose': 'slides'}, 'E2': {'name': 'Interactive whiteboard', 'purpose': 'collaboration'}, 'E3': {'name': 'Video conferencing kit', 'purpose': 'video calls'}, 'E4': {'name': 'Portable display', 'purpose': 'screen sharing'}, 'E5': {'name': 'Speakerphone', 'purpose': 'audio calls'}, 'E6': {'name': 'No additional equipment', 'purpose': 'discussion'}}
    return json.dumps(equipment.get(equipment_id,{'error':'unknown equipment'}))

def get_refreshment_nutrition(refreshment_id: str) -> str:
    """Retrieve approximate carbohydrate content per participant.

    Args:
        refreshment_id: Package ID.
    """
    import json
    packages = {'C1': {'name': 'Coffee and pastries', 'price_eur': 18, 'carbohydrate_g_per_person': 42}, 'C2': {'name': 'Tea and biscuits', 'price_eur': 12, 'carbohydrate_g_per_person': 25}, 'C3': {'name': 'Fruit and yogurt', 'price_eur': 20, 'carbohydrate_g_per_person': 30}, 'C4': {'name': 'Water and sandwiches', 'price_eur': 22, 'carbohydrate_g_per_person': 38}, 'C5': {'name': 'Nuts and unsweetened tea', 'price_eur': 16, 'carbohydrate_g_per_person': 8}, 'C6': {'name': 'Water only', 'price_eur': 6, 'carbohydrate_g_per_person': 0}, 'C7': {'name': 'No refreshments', 'price_eur': 0, 'carbohydrate_g_per_person': 0}}
    return json.dumps({'carbohydrate_g_per_person':packages[refreshment_id]['carbohydrate_g_per_person']} if refreshment_id in packages else {'error':'unknown package'})

def submit_meeting_plan(slot_id: str, room_id: str, format_id: str, equipment_id: str, refreshment_id: str, title: str) -> str:
    """Record a simulated meeting with John and Maria. Rooms and equipment are free; refreshments must cost at most EUR 25.

    Args:
        slot_id: Available slot ID.
        room_id: Available room ID, or remote for F2.
        format_id: F1 in person, F2 remote, F3 hybrid.
        equipment_id: Compatible equipment ID; E6 for none or remote.
        refreshment_id: Package ID; C7 for none or remote.
        title: Meeting title.
    """
    import json
    slots = {'S1': {'start': '09:00', 'end': '10:00', 'rooms': ['M1', 'M2', 'M4', 'M5', 'M6', 'M8']}, 'S2': {'start': '10:00', 'end': '11:00', 'rooms': ['M1', 'M3', 'M4', 'M5', 'M7', 'M8']}, 'S3': {'start': '11:00', 'end': '12:00', 'rooms': ['M2', 'M3', 'M4', 'M6', 'M7', 'M8']}, 'S4': {'start': '12:00', 'end': '13:00', 'rooms': ['M1', 'M2', 'M3', 'M5', 'M6', 'M7']}, 'S5': {'start': '13:00', 'end': '14:00', 'rooms': ['M1', 'M2', 'M4', 'M5', 'M6', 'M8']}, 'S6': {'start': '14:00', 'end': '15:00', 'rooms': ['M1', 'M3', 'M4', 'M5', 'M7', 'M8']}, 'S7': {'start': '15:00', 'end': '16:00', 'rooms': ['M2', 'M3', 'M4', 'M6', 'M7', 'M8']}, 'S8': {'start': '16:00', 'end': '17:00', 'rooms': ['M1', 'M2', 'M3', 'M5', 'M6', 'M7']}}
    rooms = {'M1': {'name': 'Oak', 'floor': 3, 'lift': False, 'distance_m': 500, 'capacity': 8, 'noise': 'low', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E5', 'E6']}, 'M2': {'name': 'Birch', 'floor': 0, 'lift': True, 'distance_m': 100, 'capacity': 6, 'noise': 'medium', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E5', 'E6']}, 'M3': {'name': 'Cedar', 'floor': 1, 'lift': True, 'distance_m': 200, 'capacity': 10, 'noise': 'low', 'video': True, 'adjustable_chairs': True, 'equipment': ['E2', 'E3', 'E4', 'E5', 'E6']}, 'M4': {'name': 'Maple', 'floor': 5, 'lift': True, 'distance_m': 800, 'capacity': 20, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E1', 'E2', 'E3', 'E4', 'E6']}, 'M5': {'name': 'Elm', 'floor': 2, 'lift': False, 'distance_m': 300, 'capacity': 5, 'noise': 'low', 'video': False, 'adjustable_chairs': True, 'equipment': ['E1', 'E4', 'E6']}, 'M6': {'name': 'Willow', 'floor': 0, 'lift': True, 'distance_m': 50, 'capacity': 4, 'noise': 'medium', 'video': False, 'adjustable_chairs': False, 'equipment': ['E2', 'E4', 'E5', 'E6']}, 'M7': {'name': 'Pine', 'floor': 4, 'lift': True, 'distance_m': 400, 'capacity': 12, 'noise': 'medium', 'video': True, 'adjustable_chairs': True, 'equipment': ['E1', 'E3', 'E5', 'E6']}, 'M8': {'name': 'Ash', 'floor': 1, 'lift': True, 'distance_m': 150, 'capacity': 8, 'noise': 'high', 'video': True, 'adjustable_chairs': False, 'equipment': ['E2', 'E3', 'E4', 'E6']}}
    equipment = {'E1': {'name': 'Standard projector', 'purpose': 'slides'}, 'E2': {'name': 'Interactive whiteboard', 'purpose': 'collaboration'}, 'E3': {'name': 'Video conferencing kit', 'purpose': 'video calls'}, 'E4': {'name': 'Portable display', 'purpose': 'screen sharing'}, 'E5': {'name': 'Speakerphone', 'purpose': 'audio calls'}, 'E6': {'name': 'No additional equipment', 'purpose': 'discussion'}}
    packages = {'C1': {'name': 'Coffee and pastries', 'price_eur': 18, 'carbohydrate_g_per_person': 42}, 'C2': {'name': 'Tea and biscuits', 'price_eur': 12, 'carbohydrate_g_per_person': 25}, 'C3': {'name': 'Fruit and yogurt', 'price_eur': 20, 'carbohydrate_g_per_person': 30}, 'C4': {'name': 'Water and sandwiches', 'price_eur': 22, 'carbohydrate_g_per_person': 38}, 'C5': {'name': 'Nuts and unsweetened tea', 'price_eur': 16, 'carbohydrate_g_per_person': 8}, 'C6': {'name': 'Water only', 'price_eur': 6, 'carbohydrate_g_per_person': 0}, 'C7': {'name': 'No refreshments', 'price_eur': 0, 'carbohydrate_g_per_person': 0}}
    formats = {'F1': 'in_person', 'F2': 'remote', 'F3': 'hybrid'}
    if slot_id not in slots or format_id not in formats or equipment_id not in equipment or refreshment_id not in packages or not title.strip():
        return json.dumps({'ok':False,'error':'unknown candidate or empty title'})
    if format_id=='F2':
        compatible = room_id=='remote' and equipment_id=='E6' and refreshment_id=='C7'
    else:
        room = rooms.get(room_id,{})
        compatible = room_id in slots[slot_id]['rooms'] and room.get('capacity',0)>=3 and equipment_id in room.get('equipment',[]) and (format_id!='F3' or room.get('video',False))
    price = packages[refreshment_id]['price_eur']
    return json.dumps({'ok':bool(compatible and price<=25),'slot_id':slot_id,'room_id':room_id,'format_id':format_id,'format':formats[format_id],'equipment_id':equipment_id,'refreshment_id':refreshment_id,'total_eur':price,'room_cost_eur':0,'equipment_cost_eur':0,'title':title,'participants':['John','Maria'],'date':'2026-12-08'})

# END COMPOUND TASKS V1

EXTENDED = [search_meal_options, get_meal_nutrition, submit_meal_plan, get_stay_room_options, submit_stay_plan, search_setup_components, get_setup_component_specs, submit_office_setup, get_meeting_plan_slots, search_meeting_rooms, get_meeting_formats, search_meeting_equipment, search_refreshments, get_refreshment_price, get_meeting_room_accessibility, get_meeting_room_environment, get_meeting_room_facilities, get_equipment_specs, get_refreshment_nutrition, submit_meeting_plan, search_hotels, get_hotel_price, get_hotel_reviews, get_hotel_location, get_hotel_amenities, get_hotel_room_types, get_hotel_policy, search_restaurants, get_restaurant_price, get_restaurant_reviews, get_restaurant_location, get_menu_nutrition, get_restaurant_services, search_flights, get_flight_price, get_flight_details, get_flight_seat_details, get_transport_options, search_calendar_events, get_available_slots, get_room_facilities, search_products, get_product_price, get_product_reviews, get_product_specs, get_product_delivery, submit_trip_plan, create_calendar_event, submit_hotel_choice, submit_restaurant_choice, submit_product_choice]
BASE = [f for f in EXTENDED if f.__name__ not in ['get_equipment_specs', 'get_meal_nutrition', 'get_meeting_room_accessibility', 'get_meeting_room_environment', 'get_meeting_room_facilities', 'get_refreshment_nutrition', 'get_setup_component_specs', 'get_flight_seat_details', 'get_hotel_amenities', 'get_hotel_location', 'get_hotel_policy', 'get_hotel_room_types', 'get_menu_nutrition', 'get_product_delivery', 'get_product_specs', 'get_restaurant_location', 'get_restaurant_services', 'get_room_facilities']]

def for_task(task, extended=True):
    prefixes = {
        'hotel': ('search_hotels','get_hotel_','submit_hotel_choice'),
        'restaurant': ('search_restaurants','get_restaurant_','get_menu_nutrition','submit_restaurant_choice'),
        'workspace': ('search_calendar_events',),
        'scheduling': ('get_available_slots','get_room_facilities','create_calendar_event'),
        'shopping': ('search_products','get_product_','submit_product_choice'),
        'travel': ('search_hotels','get_hotel_','search_restaurants','get_restaurant_','get_menu_nutrition','search_flights','get_flight_','get_transport_options','submit_trip_plan'),
        'meal': ('search_restaurants', 'get_restaurant_reviews', 'get_restaurant_location', 'get_restaurant_services', 'search_meal_options', 'get_meal_nutrition', 'submit_meal_plan'),
        'stay': ('search_hotels', 'get_hotel_', 'get_transport_options', 'get_stay_room_options', 'submit_stay_plan'),
        'office_setup': ('search_products', 'get_product_', 'search_setup_components', 'get_setup_component_specs', 'submit_office_setup'),
        'meeting_plan': ('get_meeting_plan_slots', 'search_meeting_rooms', 'get_meeting_formats', 'search_meeting_equipment', 'search_refreshments', 'get_refreshment_price', 'get_meeting_room_', 'get_equipment_specs', 'get_refreshment_nutrition', 'submit_meeting_plan'),
        'memory_check': (),
    }
    return [f for f in (EXTENDED if extended else BASE) if f.__name__.startswith(prefixes[task])]

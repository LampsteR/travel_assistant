"""
Travel Knowledge Base for India - Optimized for Groq API
Comprehensive travel information optimized for fast retrieval and Groq's response patterns.
"""

from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum

class TravelCategory(Enum):
    """Travel categories optimized for Groq"""
    HERITAGE = "heritage"
    ADVENTURE = "adventure"
    PILGRIMAGE = "pilgrimage"
    BEACH = "beach"
    HILL_STATION = "hill_station"
    WILDLIFE = "wildlife"
    CULTURAL = "cultural"
    URBAN = "urban"

class BookingType(Enum):
    """Types of bookings"""
    FLIGHT = "flight"
    HOTEL = "hotel"
    TRAIN = "train"
    BUS = "bus"
    ACTIVITY = "activity"
    PACKAGE = "package"

@dataclass
class Destination:
    """Destination information optimized for Groq responses"""
    name: str
    state: str
    category: TravelCategory
    best_time: List[str]
    duration: str
    budget_range: str
    highlights: List[str]
    safety_rating: int  # 1-5 scale
    accessibility: str
    local_language: str
    emergency_contacts: Dict[str, str]
    # Groq-optimized fields
    quick_summary: str  # One-line description for fast responses
    must_do: List[str]  # Top 3-5 activities
    local_tips: List[str]  # Practical tips

@dataclass
class BookingProcess:
    """Booking process information optimized for Groq"""
    type: BookingType
    platforms: List[str]
    best_practices: List[str]
    cancellation_policy: str
    refund_process: str
    required_documents: List[str]
    tips: List[str]
    # Groq-optimized fields
    quick_steps: List[str]  # Simplified booking steps
    common_mistakes: List[str]  # What to avoid

@dataclass
class SafetyGuideline:
    """Safety guidelines optimized for Groq"""
    category: str
    guidelines: List[str]
    emergency_numbers: List[str]
    local_customs: List[str]
    health_precautions: List[str]
    weather_warnings: List[str]
    # Groq-optimized fields
    priority_tips: List[str]  # Most important safety tips
    quick_checklist: List[str]  # Safety checklist

class GroqIndiaTravelKnowledge:
    """Groq-optimized India travel knowledge base"""
    
    def __init__(self):
        self.destinations = self._initialize_destinations()
        self.booking_processes = self._initialize_booking_processes()
        self.safety_guidelines = self._initialize_safety_guidelines()
        self.seasonal_info = self._initialize_seasonal_info()
        self.local_customs = self._initialize_local_customs()
        self.emergency_info = self._initialize_emergency_info()
        # Groq-optimized lookup tables
        self.quick_lookup = self._build_quick_lookup()
    
    def _build_quick_lookup(self) -> Dict[str, Any]:
        """Build fast lookup tables for Groq responses"""
        return {
            "popular_destinations": ["Jaipur", "Goa", "Kerala", "Rajasthan", "Himachal Pradesh"],
            "budget_ranges": {
                "budget": "₹1000-3000 per day",
                "mid_range": "₹3000-8000 per day", 
                "luxury": "₹8000+ per day"
            },
            "seasons": {
                "summer": "March-June",
                "monsoon": "July-September", 
                "winter": "October-February"
            },
            "emergency_numbers": {
                "police": "100",
                "fire": "101", 
                "ambulance": "102",
                "tourist_helpline": "1363"
            }
        }
    
    def _initialize_destinations(self) -> Dict[str, Destination]:
        """Initialize destination database optimized for Groq"""
        return {
            "varanasi": Destination(
                name="Varanasi",
                state="Uttar Pradesh",
                category=TravelCategory.PILGRIMAGE,
                best_time=["October-March"],
                duration="3-5 days",
                budget_range="₹2000-8000 per day",
                highlights=["Ganga Aarti", "Ghats", "Temples", "Boat rides", "Spiritual experience"],
                safety_rating=4,
                accessibility="Good",
                local_language="Hindi, Bhojpuri",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                },
                quick_summary="Sacred city on the Ganges, spiritual heart of India",
                must_do=["Attend Ganga Aarti", "Take boat ride at sunrise", "Visit Kashi Vishwanath Temple"],
                local_tips=["Dress modestly", "Remove shoes at temples", "Bargain at local markets"]
            ),
            "jaipur": Destination(
                name="Jaipur",
                state="Rajasthan",
                category=TravelCategory.HERITAGE,
                best_time=["October-March"],
                duration="4-6 days",
                budget_range="₹3000-12000 per day",
                highlights=["Amber Fort", "City Palace", "Hawa Mahal", "Jantar Mantar", "Shopping"],
                safety_rating=4,
                accessibility="Excellent",
                local_language="Hindi, Rajasthani",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                },
                quick_summary="Pink City, royal heritage, magnificent forts and palaces",
                must_do=["Visit Amber Fort", "Explore City Palace", "Shop at Johari Bazaar"],
                local_tips=["Try local sweets", "Wear comfortable shoes", "Visit early morning for better photos"]
            ),
            "goa": Destination(
                name="Goa",
                state="Goa",
                category=TravelCategory.BEACH,
                best_time=["November-March"],
                duration="5-7 days",
                budget_range="₹4000-15000 per day",
                highlights=["Beaches", "Nightlife", "Portuguese heritage", "Water sports", "Seafood"],
                safety_rating=4,
                accessibility="Good",
                local_language="Konkani, English",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                },
                quick_summary="Beach paradise with Portuguese heritage and vibrant nightlife",
                must_do=["Relax on beaches", "Try water sports", "Explore Old Goa churches"],
                local_tips=["Apply sunscreen", "Try local seafood", "Respect beach rules"]
            ),
            "shimla": Destination(
                name="Shimla",
                state="Himachal Pradesh",
                category=TravelCategory.HILL_STATION,
                best_time=["March-June", "September-December"],
                duration="4-6 days",
                budget_range="₹3000-10000 per day",
                highlights=["Mall Road", "Christ Church", "Kufri", "Toy Train", "Apple orchards"],
                safety_rating=5,
                accessibility="Good",
                local_language="Hindi, Pahari",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                },
                quick_summary="Queen of Hills, colonial charm, scenic mountain views",
                must_do=["Walk on Mall Road", "Take toy train", "Visit Kufri"],
                local_tips=["Carry warm clothes", "Book toy train in advance", "Try local apples"]
            ),
            "kerala": Destination(
                name="Kerala",
                state="Kerala",
                category=TravelCategory.CULTURAL,
                best_time=["October-March"],
                duration="7-10 days",
                budget_range="₹4000-12000 per day",
                highlights=["Backwaters", "Ayurveda", "Hill stations", "Beaches", "Wildlife"],
                safety_rating=5,
                accessibility="Good",
                local_language="Malayalam, English",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                },
                quick_summary="God's Own Country, backwaters, Ayurveda, and natural beauty",
                must_do=["Houseboat in backwaters", "Ayurvedic treatment", "Visit Munnar hills"],
                local_tips=["Book houseboats early", "Try Ayurvedic spa", "Carry rain gear"]
            ),
            "rajasthan": Destination(
                name="Rajasthan",
                state="Rajasthan",
                category=TravelCategory.HERITAGE,
                best_time=["October-March"],
                duration="10-14 days",
                budget_range="₹3000-15000 per day",
                highlights=["Desert", "Forts", "Palaces", "Culture", "Camel safaris"],
                safety_rating=4,
                accessibility="Good",
                local_language="Hindi, Rajasthani",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                },
                quick_summary="Land of Kings, magnificent forts, desert landscapes, royal heritage",
                must_do=["Desert safari in Jaisalmer", "Visit Mehrangarh Fort", "Stay in heritage hotels"],
                local_tips=["Dress for desert climate", "Try local cuisine", "Book heritage hotels"]
            )
        }
    
    def _initialize_booking_processes(self) -> Dict[BookingType, BookingProcess]:
        """Initialize booking processes optimized for Groq"""
        return {
            BookingType.FLIGHT: BookingProcess(
                type=BookingType.FLIGHT,
                platforms=["MakeMyTrip", "Cleartrip", "Yatra", "Airline websites", "Skyscanner"],
                best_practices=[
                    "Book 2-3 months in advance for better prices",
                    "Compare prices across multiple platforms",
                    "Check airline websites for exclusive deals",
                    "Consider flexible dates for better rates",
                    "Sign up for airline newsletters for special offers"
                ],
                cancellation_policy="Varies by airline, usually 24-48 hours before departure",
                refund_process="Refunds processed within 7-14 business days",
                required_documents=["Valid ID", "Passport (international)", "Visa (if required)"],
                tips=[
                    "Check baggage allowance",
                    "Arrive 2 hours early for domestic, 3 hours for international",
                    "Download airline app for mobile check-in",
                    "Keep boarding pass handy"
                ],
                quick_steps=[
                    "Choose destination and dates",
                    "Compare prices on multiple platforms", 
                    "Select preferred airline",
                    "Enter passenger details",
                    "Make payment and confirm booking"
                ],
                common_mistakes=[
                    "Booking too close to travel date",
                    "Not checking baggage policies",
                    "Ignoring cancellation terms",
                    "Not verifying passenger details"
                ]
            ),
            BookingType.HOTEL: BookingProcess(
                type=BookingType.HOTEL,
                platforms=["MakeMyTrip", "Booking.com", "Agoda", "OYO", "Airbnb"],
                best_practices=[
                    "Read recent reviews before booking",
                    "Check location on maps for convenience",
                    "Look for properties with good cancellation policies",
                    "Consider homestays for authentic local experiences",
                    "Book directly with hotels for potential upgrades"
                ],
                cancellation_policy="Usually free cancellation up to 24-48 hours before check-in",
                refund_process="Refunds processed within 3-7 business days",
                required_documents=["Valid ID", "Credit card for security deposit"],
                tips=[
                    "Check check-in/check-out times",
                    "Confirm amenities and facilities",
                    "Keep booking confirmation handy",
                    "Contact hotel directly for special requests"
                ],
                quick_steps=[
                    "Select destination and dates",
                    "Filter by budget and preferences",
                    "Read reviews and check location",
                    "Compare prices and policies",
                    "Book and confirm reservation"
                ],
                common_mistakes=[
                    "Not checking location carefully",
                    "Ignoring cancellation policies",
                    "Not reading recent reviews",
                    "Booking without checking amenities"
                ]
            ),
            BookingType.TRAIN: BookingProcess(
                type=BookingType.TRAIN,
                platforms=["IRCTC", "RailYatri", "ConfirmTkt", "MakeMyTrip"],
                best_practices=[
                    "Book through official IRCTC website",
                    "Book 120 days in advance for better availability",
                    "Check train schedules and routes",
                    "Consider Tatkal booking for urgent travel",
                    "Use IRCTC app for mobile booking"
                ],
                cancellation_policy="Cancellation charges apply based on timing",
                refund_process="Refunds credited to original payment method",
                required_documents=["Valid ID", "Mobile number for OTP"],
                tips=[
                    "Check train status before travel",
                    "Arrive at station 30 minutes early",
                    "Keep digital ticket handy",
                    "Check platform number"
                ],
                quick_steps=[
                    "Login to IRCTC",
                    "Enter source and destination",
                    "Select travel date",
                    "Choose train and class",
                    "Enter passenger details and pay"
                ],
                common_mistakes=[
                    "Not booking early enough",
                    "Wrong passenger details",
                    "Not checking train status",
                    "Missing platform information"
                ]
            )
        }
    
    def _initialize_safety_guidelines(self) -> Dict[str, SafetyGuideline]:
        """Initialize safety guidelines optimized for Groq"""
        return {
            "general": SafetyGuideline(
                category="General Safety",
                guidelines=[
                    "Keep emergency contacts handy",
                    "Share your itinerary with family/friends",
                    "Be cautious with street food initially",
                    "Keep copies of important documents",
                    "Stay aware of local customs and dress codes",
                    "Avoid isolated areas at night",
                    "Use registered taxis and transport"
                ],
                emergency_numbers=["100 (Police)", "101 (Fire)", "102 (Ambulance)", "1363 (Tourist Helpline)"],
                local_customs=[
                    "Dress modestly at religious sites",
                    "Remove shoes before entering temples",
                    "Respect local traditions and festivals",
                    "Ask permission before taking photos of people"
                ],
                health_precautions=[
                    "Drink bottled or filtered water",
                    "Eat at clean, busy restaurants",
                    "Carry basic first aid kit",
                    "Get travel insurance",
                    "Check vaccination requirements"
                ],
                weather_warnings=[
                    "Check weather forecasts",
                    "Carry appropriate clothing",
                    "Be prepared for monsoon rains",
                    "Avoid outdoor activities during extreme weather"
                ],
                priority_tips=[
                    "Always keep emergency numbers saved",
                    "Inform someone about your whereabouts",
                    "Trust your instincts about safety"
                ],
                quick_checklist=[
                    "Emergency contacts saved",
                    "Documents copied",
                    "Insurance purchased",
                    "Weather checked",
                    "Local customs researched"
                ]
            ),
            "women_travelers": SafetyGuideline(
                category="Women Travelers",
                guidelines=[
                    "Dress according to local customs",
                    "Avoid traveling alone at night",
                    "Use women-only compartments on trains",
                    "Stay in well-lit, populated areas",
                    "Trust your instincts about situations"
                ],
                emergency_numbers=["100 (Police)", "1091 (Women Helpline)", "181 (Women Safety)"],
                local_customs=[
                    "Cover shoulders and knees at religious sites",
                    "Avoid physical contact with strangers",
                    "Be respectful of local gender norms"
                ],
                health_precautions=[
                    "Carry personal hygiene products",
                    "Use trusted healthcare facilities",
                    "Be cautious with local medications"
                ],
                weather_warnings=["Dress appropriately for weather and culture"],
                priority_tips=[
                    "Stay connected with family/friends",
                    "Use trusted transportation",
                    "Avoid isolated areas"
                ],
                quick_checklist=[
                    "Women helpline numbers saved",
                    "Conservative clothing packed",
                    "Trusted contacts informed",
                    "Safe accommodation booked"
                ]
            )
        }
    
    def _initialize_seasonal_info(self) -> Dict[str, Dict[str, Any]]:
        """Initialize seasonal information optimized for Groq"""
        return {
            "summer": {
                "months": ["March", "April", "May", "June"],
                "temperature_range": "25°C - 45°C",
                "best_destinations": ["Shimla", "Manali", "Darjeeling", "Ooty", "Munnar", "Kodaikanal"],
                "avoid_destinations": ["Rajasthan", "Delhi", "Mumbai", "Goa"],
                "packing_tips": [
                    "Light cotton clothes",
                    "Sunscreen and hat",
                    "Comfortable walking shoes",
                    "Sunglasses",
                    "Water bottle"
                ],
                "health_precautions": [
                    "Stay hydrated",
                    "Avoid outdoor activities during peak heat",
                    "Use sunscreen regularly",
                    "Eat light meals",
                    "Carry oral rehydration salts"
                ],
                "activities": [
                    "Hill station visits",
                    "Early morning sightseeing",
                    "Indoor activities during peak heat",
                    "Water activities"
                ]
            },
            "monsoon": {
                "months": ["July", "August", "September"],
                "temperature_range": "22°C - 35°C",
                "best_destinations": ["Kerala", "Goa", "Munnar", "Coorg", "Cherrapunji"],
                "avoid_destinations": ["Rajasthan", "Delhi", "Mumbai (flooding risk)"],
                "packing_tips": [
                    "Rain gear and umbrella",
                    "Quick-dry clothes",
                    "Waterproof bags",
                    "Anti-fungal powder",
                    "Mosquito repellent"
                ],
                "health_precautions": [
                    "Avoid street food",
                    "Drink only bottled water",
                    "Carry mosquito repellent",
                    "Be cautious of waterborne diseases",
                    "Keep feet dry"
                ],
                "activities": [
                    "Backwater cruises",
                    "Monsoon festivals",
                    "Indoor cultural activities",
                    "Photography of lush landscapes"
                ]
            },
            "winter": {
                "months": ["October", "November", "December", "January", "February"],
                "temperature_range": "5°C - 25°C",
                "best_destinations": ["Rajasthan", "Goa", "Kerala", "Delhi", "Agra", "Varanasi"],
                "avoid_destinations": ["Leh-Ladakh (too cold)", "High altitude areas"],
                "packing_tips": [
                    "Layered clothing",
                    "Warm jacket",
                    "Comfortable walking shoes",
                    "Sunscreen (still needed)",
                    "Moisturizer"
                ],
                "health_precautions": [
                    "Stay warm",
                    "Protect against cold winds",
                    "Keep skin moisturized",
                    "Stay hydrated despite cold weather"
                ],
                "activities": [
                    "Desert safaris",
                    "Heritage site visits",
                    "Beach activities",
                    "Festival celebrations",
                    "Wildlife safaris"
                ]
            }
        }
    
    def _initialize_local_customs(self) -> Dict[str, List[str]]:
        """Initialize local customs optimized for Groq"""
        return {
            "general": [
                "Remove shoes before entering homes and temples",
                "Use right hand for eating and giving/receiving items",
                "Dress modestly, especially at religious sites",
                "Ask permission before taking photos of people",
                "Respect local festivals and traditions"
            ],
            "religious_sites": [
                "Cover head at Sikh temples",
                "Remove leather items at Jain temples",
                "Dress conservatively at all religious places",
                "Follow temple timings and rules",
                "Donate appropriately at religious sites"
            ],
            "dining": [
                "Wash hands before eating",
                "Try eating with hands (it's traditional)",
                "Don't waste food",
                "Try local specialties",
                "Be open to different flavors"
            ],
            "communication": [
                "Learn basic Hindi greetings",
                "Use respectful titles (Sir/Madam)",
                "Be patient with language barriers",
                "Use gestures and smiles",
                "Download translation apps"
            ]
        }
    
    def _initialize_emergency_info(self) -> Dict[str, Any]:
        """Initialize emergency information optimized for Groq"""
        return {
            "national_emergency": {
                "police": "100",
                "fire": "101",
                "ambulance": "102",
                "tourist_helpline": "1363"
            },
            "state_specific": {
                "delhi": {"police": "100", "women_helpline": "1091"},
                "mumbai": {"police": "100", "railway_helpline": "1512"},
                "bangalore": {"police": "100", "traffic_helpline": "103"},
                "kolkata": {"police": "100", "railway_helpline": "1512"}
            },
            "medical_emergency": {
                "general": "108",
                "private_hospitals": "Various numbers by city",
                "pharmacy_24x7": "Check local directories"
            },
            "travel_emergency": {
                "lost_passport": "Contact nearest embassy/consulate",
                "lost_luggage": "Contact airline immediately",
                "flight_delays": "Check airline website/app",
                "hotel_issues": "Contact booking platform"
            }
        }
    
    # Groq-optimized methods for fast retrieval
    def get_destination_quick_info(self, destination_name: str) -> Optional[str]:
        """Get quick summary for fast Groq responses"""
        dest = self.destinations.get(destination_name.lower())
        if dest:
            return f"{dest.quick_summary}. Best time: {', '.join(dest.best_time)}. Budget: {dest.budget_range}. Must-do: {', '.join(dest.must_do[:3])}"
        return None
    
    def get_booking_quick_steps(self, booking_type: str) -> List[str]:
        """Get quick booking steps for Groq responses"""
        booking = self.booking_processes.get(BookingType(booking_type))
        return booking.quick_steps if booking else []
    
    def get_safety_priority_tips(self, category: str = "general") -> List[str]:
        """Get priority safety tips for Groq responses"""
        safety = self.safety_guidelines.get(category)
        return safety.priority_tips if safety else []
    
    def get_seasonal_quick_info(self, season: str) -> Optional[str]:
        """Get quick seasonal info for Groq responses"""
        season_info = self.seasonal_info.get(season.lower())
        if season_info:
            return f"{season.title()} season ({', '.join(season_info['months'])}): Best for {', '.join(season_info['best_destinations'][:3])}. Avoid {', '.join(season_info['avoid_destinations'][:2])}."
        return None

# Convenience functions for Groq integration
def get_travel_knowledge() -> GroqIndiaTravelKnowledge:
    """Get the global Groq travel knowledge instance"""
    return GroqIndiaTravelKnowledge()

def get_destination_info(destination_name: str) -> Optional[Destination]:
    """Get destination information optimized for Groq"""
    knowledge = get_travel_knowledge()
    return knowledge.destinations.get(destination_name.lower())

def get_booking_tips(booking_type: BookingType) -> Optional[BookingProcess]:
    """Get booking tips optimized for Groq"""
    knowledge = get_travel_knowledge()
    return knowledge.booking_processes.get(booking_type)

def get_safety_info(category: str = "general") -> Optional[SafetyGuideline]:
    """Get safety information optimized for Groq"""
    knowledge = get_travel_knowledge()
    return knowledge.safety_guidelines.get(category)

def get_seasonal_tips(season: str) -> Optional[Dict[str, Any]]:
    """Get seasonal tips optimized for Groq"""
    knowledge = get_travel_knowledge()
    return knowledge.seasonal_info.get(season.lower())

def get_emergency_contacts() -> Dict[str, str]:
    """Get emergency contacts optimized for Groq"""
    knowledge = get_travel_knowledge()
    return knowledge.emergency_info["national_emergency"]

# Backward compatibility
IndiaTravelKnowledge = GroqIndiaTravelKnowledge

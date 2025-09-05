"""
Travel Knowledge Base for India
Comprehensive travel information including destinations, booking processes, 
safety guidelines, and seasonal information.
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum

class TravelCategory(Enum):
    """Travel categories"""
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
    """Destination information"""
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

@dataclass
class BookingProcess:
    """Booking process information"""
    type: BookingType
    platforms: List[str]
    best_practices: List[str]
    cancellation_policy: str
    refund_process: str
    required_documents: List[str]
    tips: List[str]

@dataclass
class SafetyGuideline:
    """Safety guidelines"""
    category: str
    guidelines: List[str]
    emergency_numbers: List[str]
    local_customs: List[str]
    health_precautions: List[str]
    weather_warnings: List[str]

class IndiaTravelKnowledge:
    """Comprehensive India travel knowledge base"""
    
    def __init__(self):
        self.destinations = self._initialize_destinations()
        self.booking_processes = self._initialize_booking_processes()
        self.safety_guidelines = self._initialize_safety_guidelines()
        self.seasonal_info = self._initialize_seasonal_info()
        self.local_customs = self._initialize_local_customs()
        self.emergency_info = self._initialize_emergency_info()
    
    def _initialize_destinations(self) -> Dict[str, Destination]:
        """Initialize destination database"""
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
                }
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
                }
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
                }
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
                }
            ),
            "kerala": Destination(
                name="Kerala",
                state="Kerala",
                category=TravelCategory.CULTURAL,
                best_time=["October-March"],
                duration="7-10 days",
                budget_range="₹5000-20000 per day",
                highlights=["Backwaters", "Ayurveda", "Beaches", "Hill stations", "Wildlife"],
                safety_rating=5,
                accessibility="Excellent",
                local_language="Malayalam, English",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                }
            ),
            "ladakh": Destination(
                name="Ladakh",
                state="Ladakh",
                category=TravelCategory.ADVENTURE,
                best_time=["June-September"],
                duration="8-12 days",
                budget_range="₹6000-25000 per day",
                highlights=["Pangong Lake", "Khardungla Pass", "Monasteries", "Trekking", "Buddhist culture"],
                safety_rating=4,
                accessibility="Moderate",
                local_language="Ladakhi, Hindi",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                }
            ),
            "mumbai": Destination(
                name="Mumbai",
                state="Maharashtra",
                category=TravelCategory.URBAN,
                best_time=["October-March"],
                duration="3-5 days",
                budget_range="₹5000-20000 per day",
                highlights=["Gateway of India", "Marine Drive", "Juhu Beach", "Shopping", "Nightlife"],
                safety_rating=3,
                accessibility="Excellent",
                local_language="Marathi, Hindi, English",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                }
            ),
            "ranthambore": Destination(
                name="Ranthambore",
                state="Rajasthan",
                category=TravelCategory.WILDLIFE,
                best_time=["October-June"],
                duration="3-4 days",
                budget_range="₹8000-25000 per day",
                highlights=["Tiger Safari", "Ranthambore Fort", "Wildlife photography", "Nature trails"],
                safety_rating=4,
                accessibility="Good",
                local_language="Hindi, Rajasthani",
                emergency_contacts={
                    "police": "100",
                    "hospital": "108",
                    "tourist_helpline": "1363"
                }
            )
        }
    
    def _initialize_booking_processes(self) -> Dict[BookingType, BookingProcess]:
        """Initialize booking process information"""
        return {
            BookingType.FLIGHT: BookingProcess(
                type=BookingType.FLIGHT,
                platforms=["IndiGo", "Air India", "SpiceJet", "Vistara", "AirAsia India", "MakeMyTrip", "Goibibo"],
                best_practices=[
                    "Book 2-3 months in advance for domestic flights",
                    "Check multiple airlines for best prices",
                    "Book on Tuesdays/Wednesdays for better deals",
                    "Consider nearby airports for cheaper options",
                    "Check baggage allowance before booking"
                ],
                cancellation_policy="Varies by airline (usually 24-72 hours before departure)",
                refund_process="Refund processed within 7-15 working days",
                required_documents=["Aadhaar Card", "PAN Card", "Driving License", "Voter ID"],
                tips=[
                    "Use incognito mode for price comparison",
                    "Check for hidden charges",
                    "Book return flights together for better deals",
                    "Consider meal preferences during booking"
                ]
            ),
            BookingType.HOTEL: BookingProcess(
                type=BookingType.HOTEL,
                platforms=["Booking.com", "Agoda", "MakeMyTrip", "Goibibo", "OYO", "Airbnb"],
                best_practices=[
                    "Read recent reviews (last 3 months)",
                    "Check location on map before booking",
                    "Compare prices across platforms",
                    "Book directly with hotel for better rates",
                    "Check cancellation policy"
                ],
                cancellation_policy="Usually free cancellation 24-48 hours before check-in",
                refund_process="Refund processed within 3-7 working days",
                required_documents=["Aadhaar Card", "PAN Card", "Credit/Debit Card"],
                tips=[
                    "Book during off-season for better rates",
                    "Check for additional taxes and charges",
                    "Verify check-in/check-out times",
                    "Ask about early check-in/late check-out"
                ]
            ),
            BookingType.TRAIN: BookingProcess(
                type=BookingType.TRAIN,
                platforms=["IRCTC", "RailYatri", "Confirmtkt", "Goibibo"],
                best_practices=[
                    "Book 4-6 months in advance for popular routes",
                    "Check seat availability before booking",
                    "Use Tatkal booking for last-minute travel",
                    "Verify train schedule before booking"
                ],
                cancellation_policy="Free cancellation up to 24 hours before departure",
                refund_process="Refund processed within 3-7 working days",
                required_documents=["Aadhaar Card", "PAN Card", "IRCTC account"],
                tips=[
                    "Book AC classes for long journeys",
                    "Check platform numbers before departure",
                    "Keep emergency food and water",
                    "Use IRCTC app for real-time updates"
                ]
            ),
            BookingType.BUS: BookingProcess(
                type=BookingType.BUS,
                platforms=["RedBus", "Goibibo", "MakeMyTrip", "AbhiBus"],
                best_practices=[
                    "Book 1-2 weeks in advance",
                    "Choose Volvo/AC buses for comfort",
                    "Check bus operator reviews",
                    "Verify pickup/drop points"
                ],
                cancellation_policy="Usually free cancellation 2-4 hours before departure",
                refund_process="Refund processed within 2-5 working days",
                required_documents=["Aadhaar Card", "PAN Card"],
                tips=[
                    "Book front seats for less motion sickness",
                    "Carry essential medicines",
                    "Check bus amenities before booking",
                    "Keep emergency contacts handy"
                ]
            )
        }
    
    def _initialize_safety_guidelines(self) -> Dict[str, SafetyGuideline]:
        """Initialize safety guidelines"""
        return {
            "general": SafetyGuideline(
                category="General Safety",
                guidelines=[
                    "Always carry identification documents",
                    "Keep emergency contacts handy",
                    "Avoid traveling alone at night",
                    "Stay alert in crowded places",
                    "Keep valuables secure",
                    "Follow local laws and customs"
                ],
                emergency_numbers=["100 (Police)", "108 (Ambulance)", "101 (Fire)", "1363 (Tourist Helpline)"],
                local_customs=[
                    "Remove shoes before entering temples",
                    "Dress modestly in religious places",
                    "Ask permission before taking photos",
                    "Respect local traditions and customs"
                ],
                health_precautions=[
                    "Drink bottled or boiled water",
                    "Avoid street food if you have sensitive stomach",
                    "Carry basic medicines",
                    "Get travel insurance"
                ],
                weather_warnings=[
                    "Check weather forecast before travel",
                    "Avoid travel during extreme weather",
                    "Carry appropriate clothing",
                    "Stay hydrated in hot weather"
                ]
            ),
            "women_travelers": SafetyGuideline(
                category="Women Travelers",
                guidelines=[
                    "Dress modestly to avoid unwanted attention",
                    "Avoid traveling alone at night",
                    "Use registered taxis/ride-sharing apps",
                    "Stay in well-lit, populated areas",
                    "Trust your instincts",
                    "Keep family/friends informed of your whereabouts"
                ],
                emergency_numbers=["100 (Police)", "1091 (Women Helpline)", "108 (Ambulance)"],
                local_customs=[
                    "Cover shoulders and knees in conservative areas",
                    "Avoid direct eye contact with strangers",
                    "Use female-only compartments in trains",
                    "Stay in women-friendly accommodations"
                ],
                health_precautions=[
                    "Carry sanitary products",
                    "Know location of nearby hospitals",
                    "Avoid accepting food/drinks from strangers",
                    "Keep emergency contraception if needed"
                ],
                weather_warnings=[
                    "Carry appropriate clothing for weather",
                    "Avoid isolated areas during bad weather",
                    "Stay in well-lit areas during monsoon"
                ]
            ),
            "adventure": SafetyGuideline(
                category="Adventure Travel",
                guidelines=[
                    "Always hire licensed guides",
                    "Check weather conditions before activities",
                    "Carry proper safety equipment",
                    "Inform someone about your itinerary",
                    "Don't exceed your skill level",
                    "Follow safety instructions carefully"
                ],
                emergency_numbers=["100 (Police)", "108 (Ambulance)", "112 (Emergency)"],
                local_customs=[
                    "Respect local guides and porters",
                    "Follow local trekking rules",
                    "Don't litter in natural areas",
                    "Respect wildlife and maintain distance"
                ],
                health_precautions=[
                    "Get proper acclimatization for high altitude",
                    "Carry first aid kit",
                    "Stay hydrated",
                    "Know symptoms of altitude sickness"
                ],
                weather_warnings=[
                    "Check weather forecast for activities",
                    "Avoid activities during storms",
                    "Carry appropriate gear for weather",
                    "Have backup plans for bad weather"
                ]
            )
        }
    
    def _initialize_seasonal_info(self) -> Dict[str, Dict[str, Any]]:
        """Initialize seasonal information"""
        return {
            "summer": {
                "months": ["March", "April", "May", "June"],
                "temperature_range": "25°C - 45°C",
                "best_destinations": [
                    "Shimla", "Manali", "Darjeeling", "Ooty", "Munnar", 
                    "Kodaikanal", "Mussoorie", "Nainital", "Ladakh"
                ],
                "avoid_destinations": [
                    "Rajasthan", "Delhi", "Mumbai", "Chennai", "Kolkata"
                ],
                "packing_tips": [
                    "Light cotton clothes",
                    "Sunscreen and hat",
                    "Sunglasses",
                    "Water bottle",
                    "Light jacket for hill stations"
                ],
                "health_precautions": [
                    "Stay hydrated",
                    "Avoid outdoor activities during peak hours",
                    "Use sunscreen",
                    "Carry ORS packets"
                ]
            },
            "monsoon": {
                "months": ["July", "August", "September"],
                "temperature_range": "20°C - 35°C",
                "best_destinations": [
                    "Kerala", "Goa", "Western Ghats", "Northeast India",
                    "Munnar", "Coorg", "Shillong"
                ],
                "avoid_destinations": [
                    "Desert regions", "High altitude areas", "Beach destinations"
                ],
                "packing_tips": [
                    "Raincoat or umbrella",
                    "Waterproof shoes",
                    "Quick-dry clothes",
                    "Mosquito repellent",
                    "Waterproof bag for electronics"
                ],
                "health_precautions": [
                    "Avoid street food",
                    "Drink boiled water",
                    "Carry anti-malarial medication",
                    "Check for water-borne diseases"
                ]
            },
            "winter": {
                "months": ["October", "November", "December", "January", "February"],
                "temperature_range": "5°C - 25°C",
                "best_destinations": [
                    "Rajasthan", "Goa", "Kerala", "South India",
                    "Wildlife parks", "Desert regions"
                ],
                "avoid_destinations": [
                    "High altitude areas", "Ladakh", "Spiti Valley"
                ],
                "packing_tips": [
                    "Warm clothes and jackets",
                    "Thermal wear",
                    "Warm socks and gloves",
                    "Moisturizer",
                    "Lip balm"
                ],
                "health_precautions": [
                    "Layer clothing",
                    "Stay warm",
                    "Carry cold medicines",
                    "Check for respiratory issues"
                ]
            }
        }
    
    def _initialize_local_customs(self) -> Dict[str, List[str]]:
        """Initialize local customs and etiquette"""
        return {
            "general_etiquette": [
                "Greet with 'Namaste' with folded hands",
                "Remove shoes before entering homes/temples",
                "Use right hand for eating and giving/receiving items",
                "Avoid public displays of affection",
                "Dress modestly, especially in rural areas",
                "Ask permission before taking photos of people"
            ],
            "religious_places": [
                "Cover head in Sikh gurdwaras",
                "Remove shoes and leather items in temples",
                "Dress conservatively",
                "Maintain silence in prayer areas",
                "Don't point feet towards deities",
                "Follow specific customs for each religion"
            ],
            "dining_etiquette": [
                "Wash hands before eating",
                "Use right hand for eating",
                "Don't waste food",
                "Try local cuisine respectfully",
                "Ask about ingredients if you have allergies",
                "Tip appropriately (10-15%)"
            ],
            "communication": [
                "Speak softly and respectfully",
                "Use formal language with elders",
                "Avoid pointing with index finger",
                "Nod head for yes, shake for no",
                "Respect personal space",
                "Learn basic local phrases"
            ]
        }
    
    def _initialize_emergency_info(self) -> Dict[str, Any]:
        """Initialize emergency information"""
        return {
            "emergency_numbers": {
                "police": "100",
                "ambulance": "108",
                "fire": "101",
                "tourist_helpline": "1363",
                "women_helpline": "1091",
                "railway_helpline": "139",
                "airport_helpline": "1800-111-111"
            },
            "major_hospitals": {
                "delhi": ["AIIMS", "Safdarjung Hospital", "Apollo Hospital"],
                "mumbai": ["JJ Hospital", "KEM Hospital", "Lilavati Hospital"],
                "bangalore": ["Victoria Hospital", "Manipal Hospital", "Fortis Hospital"],
                "chennai": ["Government General Hospital", "Apollo Hospital", "Fortis Hospital"],
                "kolkata": ["SSKM Hospital", "AMRI Hospital", "Apollo Hospital"]
            },
            "embassies": {
                "usa": "New Delhi, Mumbai, Chennai, Kolkata, Hyderabad",
                "uk": "New Delhi, Mumbai, Chennai, Kolkata",
                "canada": "New Delhi, Mumbai, Chandigarh",
                "australia": "New Delhi, Mumbai, Chennai",
                "germany": "New Delhi, Mumbai, Chennai, Kolkata"
            }
        }
    
    # Public methods for accessing knowledge
    def get_destination_info(self, destination_name: str) -> Optional[Destination]:
        """Get information about a specific destination"""
        return self.destinations.get(destination_name.lower())
    
    def get_booking_process(self, booking_type: BookingType) -> Optional[BookingProcess]:
        """Get booking process information"""
        return self.booking_processes.get(booking_type)
    
    def get_safety_guidelines(self, category: str) -> Optional[SafetyGuideline]:
        """Get safety guidelines for a category"""
        return self.safety_guidelines.get(category)
    
    def get_seasonal_info(self, season: str) -> Optional[Dict[str, Any]]:
        """Get seasonal information"""
        return self.seasonal_info.get(season)
    
    def get_local_customs(self, category: str) -> List[str]:
        """Get local customs for a category"""
        return self.local_customs.get(category, [])
    
    def get_emergency_numbers(self) -> Dict[str, str]:
        """Get emergency contact numbers"""
        return self.emergency_info["emergency_numbers"]
    
    def search_destinations(self, category: TravelCategory = None, state: str = None) -> List[Destination]:
        """Search destinations by category or state"""
        results = []
        for dest in self.destinations.values():
            if category and dest.category != category:
                continue
            if state and dest.state.lower() != state.lower():
                continue
            results.append(dest)
        return results
    
    def get_destinations_by_budget(self, budget_range: str) -> List[Destination]:
        """Get destinations by budget range"""
        results = []
        for dest in self.destinations.values():
            if budget_range.lower() in dest.budget_range.lower():
                results.append(dest)
        return results

# Global knowledge base instance
travel_knowledge = IndiaTravelKnowledge()

# Export functions
def get_travel_knowledge() -> IndiaTravelKnowledge:
    """Get the global travel knowledge base"""
    return travel_knowledge

def get_destination_info(destination_name: str) -> Optional[Destination]:
    """Get information about a destination"""
    return travel_knowledge.get_destination_info(destination_name)

def get_booking_tips(booking_type: BookingType) -> Optional[BookingProcess]:
    """Get booking tips for a specific type"""
    return travel_knowledge.get_booking_process(booking_type)

def get_safety_info(category: str) -> Optional[SafetyGuideline]:
    """Get safety information for a category"""
    return travel_knowledge.get_safety_guidelines(category)

def get_seasonal_tips(season: str) -> Optional[Dict[str, Any]]:
    """Get seasonal travel tips"""
    return travel_knowledge.get_seasonal_info(season)

def get_emergency_contacts() -> Dict[str, str]:
    """Get emergency contact numbers"""
    return travel_knowledge.get_emergency_numbers()

# Example usage functions
def create_destination_summary(destination_name: str) -> str:
    """Create a summary for a destination"""
    dest = get_destination_info(destination_name)
    if not dest:
        return f"Destination '{destination_name}' not found in knowledge base."
    
    return f"""
Destination: {dest.name}, {dest.state}
Category: {dest.category.value}
Best Time: {', '.join(dest.best_time)}
Duration: {dest.duration}
Budget: {dest.budget_range}
Highlights: {', '.join(dest.highlights)}
Safety Rating: {dest.safety_rating}/5
Emergency Contacts: {dest.emergency_contacts}
"""

def create_booking_guide(booking_type: BookingType) -> str:
    """Create a booking guide"""
    process = get_booking_tips(booking_type)
    if not process:
        return f"Booking type '{booking_type.value}' not found."
    
    return f"""
Booking Guide: {booking_type.value.title()}
Platforms: {', '.join(process.platforms)}
Best Practices:
{chr(10).join(f'- {tip}' for tip in process.best_practices)}
Tips:
{chr(10).join(f'- {tip}' for tip in process.tips)}
Required Documents: {', '.join(process.required_documents)}
Cancellation Policy: {process.cancellation_policy}
"""

def create_safety_guide(category: str) -> str:
    """Create a safety guide"""
    safety = get_safety_info(category)
    if not safety:
        return f"Safety category '{category}' not found."
    
    return f"""
Safety Guide: {safety.category}
Guidelines:
{chr(10).join(f'- {guideline}' for guideline in safety.guidelines)}
Emergency Numbers: {', '.join(safety.emergency_numbers)}
Local Customs:
{chr(10).join(f'- {custom}' for custom in safety.local_customs)}
Health Precautions:
{chr(10).join(f'- {precaution}' for precaution in safety.health_precautions)}
"""

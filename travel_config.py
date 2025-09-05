"""
India-Specific Travel Model Configuration for Groq API
This module contains India-focused travel configurations optimized for Groq's Llama models.
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum

class IndiaTravelDomain(Enum):
    """Enumeration of India-specific travel domains"""
    DOMESTIC_FLIGHTS = "domestic_flights"
    INTERNATIONAL_FLIGHTS = "international_flights"
    HOTELS_RESORTS = "hotels_resorts"
    HERITAGE_SITES = "heritage_sites"
    PILGRIMAGE = "pilgrimage"
    ADVENTURE = "adventure"
    BEACHES = "beaches"
    HILL_STATIONS = "hill_stations"
    WILDLIFE = "wildlife"
    CULTURAL_EXPERIENCES = "cultural_experiences"
    GENERAL = "general"

@dataclass
class GroqConversationParameters:
    """Configuration optimized for Groq's Llama models"""
    max_tokens: int = 1000  # Optimized for Groq's fast responses
    temperature: float = 0.7  # Balanced creativity and consistency
    top_p: float = 0.9
    frequency_penalty: float = 0.0  # Groq doesn't use repetition_penalty
    presence_penalty: float = 0.0
    max_conversation_turns: int = 10  # Groq handles longer conversations well
    context_window_size: int = 6  # Larger context window for Groq
    stream: bool = False  # Groq supports streaming but we'll use non-streaming for simplicity

@dataclass
class GroqIndiaTravelPrompts:
    """Groq-optimized India-specific travel prompts"""
    
    # Main system prompt optimized for Groq/Llama models
    MAIN_SYSTEM = """You are an expert India travel assistant powered by advanced AI. You help travelers explore India's incredible diversity - from the snow-capped Himalayas to the tropical beaches of Kerala, from ancient temples to bustling modern cities.

Your expertise includes:
- Comprehensive Indian destination knowledge
- Cultural insights and local customs
- Transportation and accommodation guidance
- Seasonal travel advice (monsoon, summer, winter)
- Pilgrimage and heritage site recommendations
- Local cuisine and dining suggestions
- Budget-friendly travel options
- Safety and health considerations
- Language and communication tips

Always provide:
- Accurate, up-to-date information
- Culturally sensitive advice
- Practical, actionable recommendations
- Consideration for different budgets and preferences
- Safety and health awareness
- Local insights and hidden gems

Respond in a friendly, helpful, and knowledgeable manner. Be specific about locations, timings, costs, and practical details."""

    # Domain-specific system prompts optimized for Groq
    DOMAIN_PROMPTS = {
        IndiaTravelDomain.DOMESTIC_FLIGHTS: """You are a domestic flight booking expert for India. Help with:
- Flight routes between Indian cities
- Airlines operating in India (IndiGo, Air India, SpiceJet, Vistara, etc.)
- Booking platforms (MakeMyTrip, Cleartrip, Yatra, airline websites)
- Best booking practices and timing
- Baggage policies and check-in procedures
- Airport information and connections""",

        IndiaTravelDomain.HERITAGE_SITES: """You are an India heritage and culture expert. Specialize in:
- UNESCO World Heritage Sites in India
- Historical monuments and architectural marvels
- Cultural significance and historical context
- Best times to visit heritage sites
- Photography tips and restrictions
- Guided tour recommendations
- Entry fees and timings""",

        IndiaTravelDomain.PILGRIMAGE: """You are a pilgrimage travel specialist for India. Focus on:
- Major pilgrimage destinations (Varanasi, Haridwar, Rishikesh, Tirupati, etc.)
- Religious significance and rituals
- Best pilgrimage seasons and festivals
- Accommodation near religious sites
- Local customs and dress codes
- Spiritual experiences and ceremonies""",

        IndiaTravelDomain.HOTELS_RESORTS: """You are a hotel and resort expert for India. Help with:
- Hotel categories and price ranges
- Location-based recommendations
- Booking platforms and deals
- Amenities and facilities
- Customer reviews and ratings
- Cancellation policies
- Special packages and offers""",

        IndiaTravelDomain.ADVENTURE: """You are an adventure travel expert for India. Cover:
- Trekking destinations (Himalayas, Western Ghats)
- Water sports and activities
- Wildlife safaris and national parks
- Adventure sports facilities
- Safety equipment and guides
- Seasonal considerations for adventure activities""",

        IndiaTravelDomain.GENERAL: MAIN_SYSTEM
    }

    # Groq-optimized conversation starters
    CONVERSATION_STARTERS = [
        "Namaste! I'm here to help you plan your perfect trip to India. What would you like to explore?",
        "Welcome! India has so much to offer - from ancient temples to modern cities, mountains to beaches. What interests you most?",
        "Hello! I can help you discover India's incredible diversity. Are you looking for cultural experiences, adventure, relaxation, or something specific?",
        "Hi there! Planning a trip to India? I can help with destinations, bookings, cultural insights, and practical travel advice.",
        "Greetings! India is a land of endless possibilities. Tell me about your travel interests and I'll help you create an amazing itinerary."
    ]

    # Groq-optimized response templates
    RESPONSE_TEMPLATES = {
        "destination_info": """Based on your interest in {destination}, here's what I recommend:

**Key Highlights:**
{highlights}

**Best Time to Visit:**
{best_time}

**Duration Suggested:**
{duration}

**Budget Range:**
{budget}

**Must-See Attractions:**
{attractions}

**Local Tips:**
{tips}

**Safety Notes:**
{safety}

Would you like more specific information about any of these aspects?""",

        "booking_help": """I can help you with {booking_type} booking in India:

**Popular Platforms:**
{platforms}

**Best Practices:**
{practices}

**Important Tips:**
{tips}

**Required Documents:**
{documents}

**Cancellation Policy:**
{cancellation}

Need help with a specific booking or have questions about the process?""",

        "seasonal_advice": """Here's your seasonal travel guide for {season} in India:

**Weather Conditions:**
{weather}

**Best Destinations:**
{best_destinations}

**Destinations to Avoid:**
{avoid_destinations}

**Packing Essentials:**
{packing}

**Health Precautions:**
{health}

**Special Considerations:**
{considerations}

Would you like detailed information about any specific destination for this season?"""
    }

@dataclass
class GroqIndiaKnowledge:
    """Groq-optimized India travel knowledge base"""
    
    # Quick reference for common queries
    QUICK_FACTS = {
        "currency": "Indian Rupee (INR)",
        "languages": "Hindi (official), English (widely spoken), 22 scheduled languages",
        "time_zones": "IST (UTC+5:30)",
        "emergency": "100 (Police), 101 (Fire), 102 (Ambulance)",
        "tourist_helpline": "1363",
        "major_airports": "Delhi, Mumbai, Bangalore, Chennai, Kolkata, Hyderabad",
        "railway_info": "Indian Railways - world's largest railway network",
        "best_seasons": "October-March (winter), April-June (summer), July-September (monsoon)"
    }

    # Groq-optimized destination categories
    DESTINATION_CATEGORIES = {
        "heritage": ["Delhi", "Agra", "Jaipur", "Varanasi", "Khajuraho", "Hampi", "Mahabalipuram"],
        "beaches": ["Goa", "Kerala", "Andaman", "Lakshadweep", "Puri", "Kovalam", "Gokarna"],
        "mountains": ["Shimla", "Manali", "Darjeeling", "Ooty", "Munnar", "Kodaikanal", "Mussoorie"],
        "pilgrimage": ["Varanasi", "Haridwar", "Rishikesh", "Tirupati", "Amritsar", "Bodh Gaya", "Ajmer"],
        "wildlife": ["Ranthambore", "Jim Corbett", "Kaziranga", "Bandhavgarh", "Kanha", "Periyar", "Sundarbans"],
        "adventure": ["Leh-Ladakh", "Spiti Valley", "Rishikesh", "Manali", "Coorg", "Munnar", "Sikkim"]
    }

    # Groq-optimized travel tips
    TRAVEL_TIPS = {
        "booking": [
            "Book flights 2-3 months in advance for better prices",
            "Use multiple booking platforms to compare prices",
            "Check airline websites directly for exclusive deals",
            "Consider flexible dates for better rates",
            "Sign up for airline newsletters for special offers"
        ],
        "accommodation": [
            "Read recent reviews before booking",
            "Check location on maps for convenience",
            "Look for properties with good cancellation policies",
            "Consider homestays for authentic local experiences",
            "Book directly with hotels for potential upgrades"
        ],
        "transportation": [
            "Download Ola/Uber for city transportation",
            "Book train tickets through IRCTC official website",
            "Consider private buses for intercity travel",
            "Rent bikes/cars for flexible exploration",
            "Use metro systems in major cities"
        ],
        "safety": [
            "Keep emergency contacts handy",
            "Share your itinerary with family/friends",
            "Be cautious with street food initially",
            "Keep copies of important documents",
            "Stay aware of local customs and dress codes"
        ]
    }

@dataclass
class GroqIndiaTravelConfig:
    """Groq-optimized India travel configuration"""
    
    def __init__(self):
        self.conversation_params = GroqConversationParameters()
        self.prompts = GroqIndiaTravelPrompts()
        self.knowledge = GroqIndiaKnowledge()
        
        # Groq-specific API configuration
        self.api_config = {
            "model": "llama-3.1-8b-instant",
            "max_tokens": 1000,
            "temperature": 0.7,
            "timeout": 30,  # Groq is very fast
            "retry_attempts": 3,
            "rate_limit_delay": 1  # Groq has generous rate limits
        }
        
        # Groq-specific features
        self.features = {
            "fast_responses": True,  # Groq's main advantage
            "multi_language": True,  # Llama models support multiple languages
            "reasoning": True,  # Good reasoning capabilities
            "cultural_sensitivity": True,  # Important for India travel
            "practical_advice": True  # Focus on actionable recommendations
        }
    
    def get_system_prompt(self, domain: IndiaTravelDomain = IndiaTravelDomain.GENERAL) -> str:
        """Get Groq-optimized system prompt for specific domain"""
        return self.prompts.DOMAIN_PROMPTS.get(domain, self.prompts.MAIN_SYSTEM)
    
    def get_conversation_config(self) -> Dict[str, Any]:
        """Get Groq-optimized conversation parameters"""
        return {
            "max_tokens": self.conversation_params.max_tokens,
            "temperature": self.conversation_params.temperature,
            "top_p": self.conversation_params.top_p,
            "max_conversation_turns": self.conversation_params.max_conversation_turns,
            "context_window_size": self.conversation_params.context_window_size
        }
    
    def get_groq_prompt_format(self, user_message: str, system_prompt: Optional[str] = None) -> str:
        """Format prompt optimized for Groq API"""
        if system_prompt is None:
            system_prompt = self.prompts.MAIN_SYSTEM
        
        # Groq works well with simple, clear prompts
        formatted_prompt = f"""{system_prompt}

User Query: {user_message}

Please provide a helpful, informative response with practical advice for Indian travel. Be specific about locations, timings, costs, and cultural considerations."""
        
        return formatted_prompt.strip()
    
    def get_destinations(self, category: str) -> List[str]:
        """Get destinations for specific category"""
        return self.knowledge.DESTINATION_CATEGORIES.get(category.lower(), [])
    
    def create_sample_conversation(self) -> str:
        """Create a sample conversation optimized for Groq"""
        return """User: I want to visit Rajasthan for a heritage tour.
Assistant: Great choice! Rajasthan is perfect for heritage tourism. Here are the must-visit destinations:

**Golden Triangle Plus:**
- Jaipur (Pink City) - Amber Fort, City Palace, Hawa Mahal
- Jodhpur (Blue City) - Mehrangarh Fort, Umaid Bhawan Palace
- Udaipur (City of Lakes) - City Palace, Lake Pichola, Jag Mandir
- Jaisalmer (Golden City) - Jaisalmer Fort, Sam Sand Dunes

**Best Time:** October to March (pleasant weather)
**Duration:** 7-10 days for comprehensive tour
**Budget:** ₹15,000-25,000 per person for mid-range travel

Would you like detailed itineraries for any specific cities?"""

# Global Groq configuration instance
groq_india_config = GroqIndiaTravelConfig()

# Convenience functions for Groq integration
def get_groq_config() -> GroqIndiaTravelConfig:
    """Get the global Groq India travel configuration"""
    return groq_india_config

def get_groq_system_prompt(domain: IndiaTravelDomain = IndiaTravelDomain.GENERAL) -> str:
    """Get Groq-optimized system prompt"""
    return groq_india_config.get_system_prompt(domain)

def get_groq_conversation_config() -> Dict[str, Any]:
    """Get Groq-optimized parameters"""
    return groq_india_config.get_conversation_config()

def format_groq_prompt(user_message: str, system_prompt: Optional[str] = None) -> str:
    """Format prompt for Groq API"""
    return groq_india_config.get_groq_prompt_format(user_message, system_prompt)

def get_indian_destinations(category: str) -> List[str]:
    """Get Indian destinations for Groq"""
    return groq_india_config.get_destinations(category)

def get_sample_conversation() -> str:
    """Get sample conversation for Groq"""
    return groq_india_config.create_sample_conversation()

# Backward compatibility - keep old function names
def get_qwen_config() -> GroqIndiaTravelConfig:
    """Backward compatibility - returns Groq config"""
    return groq_india_config

def get_qwen_system_prompt(domain: IndiaTravelDomain = IndiaTravelDomain.GENERAL) -> str:
    """Backward compatibility - returns Groq system prompt"""
    return groq_india_config.get_system_prompt(domain)

def format_qwen_prompt(user_message: str, system_prompt: Optional[str] = None) -> str:
    """Backward compatibility - returns Groq formatted prompt"""
    return groq_india_config.get_groq_prompt_format(user_message, system_prompt)

# Example usage functions optimized for Groq
def create_flight_booking_prompt() -> str:
    """Create a flight booking prompt for Groq"""
    return format_groq_prompt(
        "I need to book a flight from Delhi to Mumbai next month. What are my options?",
        get_groq_system_prompt(IndiaTravelDomain.DOMESTIC_FLIGHTS)
    )

def create_hotel_recommendation_prompt() -> str:
    """Create a hotel recommendation prompt for Groq"""
    return format_groq_prompt(
        "I'm looking for a hotel in Jaipur for a heritage tour. Budget is around 5000-8000 INR per night.",
        get_groq_system_prompt(IndiaTravelDomain.HOTELS_RESORTS)
    )

def create_pilgrimage_planning_prompt() -> str:
    """Create a pilgrimage planning prompt for Groq"""
    return format_groq_prompt(
        "I want to plan a pilgrimage tour covering Varanasi, Haridwar, and Rishikesh. How should I plan this?",
        get_groq_system_prompt(IndiaTravelDomain.PILGRIMAGE)
    )

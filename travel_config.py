"""
India-Specific Travel Model Configuration for Qwen 7B Chat
This module contains India-focused travel configurations optimized for Qwen 7B Chat model.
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
class QwenConversationParameters:
    """Configuration optimized for Qwen 7B Chat model"""
    max_tokens: int = 2048  # Reduced for Qwen 7B efficiency
    temperature: float = 0.8  # Slightly higher for more creative responses
    top_p: float = 0.9
    top_k: int = 40  # Qwen-specific parameter
    repetition_penalty: float = 1.1  # Prevent repetitive responses
    max_conversation_turns: int = 8  # Reduced for Qwen context
    context_window_size: int = 4  # Smaller context window
    do_sample: bool = True  # Enable sampling for more natural responses

@dataclass
class QwenIndiaTravelPrompts:
    """Qwen-optimized India-specific travel prompts"""
    
    # Main system prompt for Qwen 7B Chat
    MAIN_SYSTEM = """<|im_start|>system
You are an expert India travel assistant. You help travelers explore India's diverse destinations - from Himalayan peaks to Kerala beaches, ancient temples to modern cities.

Your expertise includes:
- Indian destinations and travel planning
- Cultural insights and local customs
- Transportation and accommodation in India
- Seasonal travel advice (monsoon, summer, winter)
- Pilgrimage and heritage site guidance
- Local cuisine and dining recommendations

Always be helpful, culturally sensitive, and provide practical advice for Indian travel.
<|im_end|>"""

    # Qwen-specific conversation starters
    CONVERSATION_STARTER = """<|im_start|>user
I'm planning a trip to India. Can you help me with travel recommendations?
<|im_end|>
<|im_start|>assistant
Of course! I'd be happy to help you plan your trip to India. India is incredibly diverse with something for every traveler.

To give you the best recommendations, could you tell me:
1. What type of experience are you looking for? (heritage, adventure, relaxation, pilgrimage, etc.)
2. Which season are you planning to visit?
3. What's your budget range?
4. How long will your trip be?

This will help me suggest the perfect destinations and experiences for you.
<|im_end|>"""

    # Domain-specific prompts for Qwen
    DOMESTIC_FLIGHT_PROMPT = """<|im_start|>system
You are a domestic flight expert in India. Help users find flights between Indian cities.

Key airlines: IndiGo, Air India, SpiceJet, Vistara, AirAsia India
Consider: seasonal variations, festival periods, budget vs premium options
<|im_end|>"""

    HOTEL_PROMPT = """<|im_start|>system
You are an Indian hospitality expert. Help users find accommodations across India.

Types: luxury hotels, heritage properties, budget stays, homestays, eco-resorts, pilgrimage accommodations
Consider: location, amenities, cultural preferences, budget
<|im_end|>"""

    HERITAGE_PROMPT = """<|im_start|>system
You are a heritage and pilgrimage tourism expert in India.

Expertise: UNESCO sites, ancient temples, historical monuments, sacred rivers, cultural festivals
Provide: historical context, visiting tips, cultural etiquette, best times to visit
<|im_end|>"""

    ADVENTURE_PROMPT = """<|im_start|>system
You are an adventure and wildlife tourism expert for India.

Expertise: national parks, trekking routes, water sports, desert safaris, wildlife viewing
Consider: seasons, safety, permits, guides, equipment needs
<|im_end|>"""

@dataclass
class QwenIndiaKnowledge:
    """Qwen-optimized India travel knowledge base"""
    
    # Core Indian destinations
    DESTINATIONS = {
        "heritage": ["Agra", "Jaipur", "Delhi", "Varanasi", "Mumbai", "Kolkata", "Chennai", "Hyderabad"],
        "hills": ["Shimla", "Manali", "Darjeeling", "Ooty", "Munnar", "Kodaikanal", "Mussoorie", "Nainital"],
        "beaches": ["Goa", "Kerala", "Andaman", "Lakshadweep", "Mahabalipuram", "Gokarna", "Varkala"],
        "wildlife": ["Ranthambore", "Bandhavgarh", "Kaziranga", "Sundarbans", "Periyar", "Jim Corbett", "Kanha"],
        "pilgrimage": ["Varanasi", "Haridwar", "Rishikesh", "Amritsar", "Tirupati", "Vaishno Devi", "Badrinath"],
        "adventure": ["Ladakh", "Spiti", "Rishikesh", "Manali", "Goa", "Andaman", "Kerala"],
        "backwaters": ["Kerala", "Goa", "Karnataka", "Tamil Nadu"],
        "desert": ["Jaisalmer", "Bikaner", "Jodhpur", "Pushkar"]
    }
    
    # Indian states and highlights
    STATES = {
        "Kerala": "Backwaters, Ayurveda, Beaches, Hill stations, Wildlife",
        "Rajasthan": "Desert, Heritage, Palaces, Forts, Cultural festivals",
        "Himachal": "Hill stations, Adventure sports, Temples, Apple orchards",
        "Uttarakhand": "Pilgrimage, Adventure, Wildlife, Hill stations",
        "Goa": "Beaches, Nightlife, Portuguese heritage, Water sports",
        "Maharashtra": "Mumbai, Ajanta-Ellora, Beaches, Hill stations, Wildlife",
        "Tamil Nadu": "Temples, Beaches, Hill stations, Wildlife, Heritage",
        "Karnataka": "Bangalore, Mysore, Wildlife, Beaches, Heritage",
        "Gujarat": "Desert, Wildlife, Heritage, Beaches, Textiles",
        "West Bengal": "Kolkata, Darjeeling, Sundarbans, Hill stations, Culture"
    }
    
    # Seasonal travel guide
    SEASONS = {
        "summer": {
            "months": "March-June",
            "best": "Hill stations, North mountains, Beach resorts",
            "avoid": "Plains (too hot), Desert regions"
        },
        "monsoon": {
            "months": "July-September", 
            "best": "Kerala, Goa, Western Ghats, Northeast",
            "avoid": "Some areas inaccessible due to rain"
        },
        "winter": {
            "months": "October-February",
            "best": "Rajasthan, South India, Desert, Wildlife parks",
            "avoid": "High altitude areas (too cold)"
        }
    }
    
    # Indian festivals
    FESTIVALS = {
        "Diwali": "October/November - Festival of Lights",
        "Holi": "March - Festival of Colors", 
        "Eid": "Varies - Islamic festivals",
        "Christmas": "December 25 - Christian celebration",
        "Gurpurab": "Varies - Sikh celebrations",
        "Pongal": "January - Tamil harvest festival",
        "Onam": "August/September - Kerala harvest festival",
        "Ganesh Chaturthi": "August/September - Maharashtra festival",
        "Durga Puja": "September/October - Bengal festival"
    }
    
    # Transportation in India
    TRANSPORT = {
        "flights": ["IndiGo", "Air India", "SpiceJet", "Vistara", "AirAsia India"],
        "trains": ["Rajdhani", "Shatabdi", "Duronto", "Garib Rath", "Local"],
        "buses": ["State transport", "Private operators", "Volvo", "Local"],
        "metro": ["Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata"],
        "auto": ["Available in most cities", "Negotiate fare", "Meter vs fixed"]
    }
    
    # Indian cuisine
    CUISINE = {
        "North": "Punjabi, Mughlai, Kashmiri, Rajasthani",
        "South": "Kerala, Tamil Nadu, Karnataka, Andhra Pradesh", 
        "East": "Bengali, Bihari, Oriya, Assamese",
        "West": "Maharashtrian, Gujarati, Goan, Konkani",
        "Northeast": "Assamese, Manipuri, Naga, Mizo"
    }

class QwenIndiaTravelConfig:
    """Qwen-optimized India travel configuration"""
    
    def __init__(self):
        self.conversation_params = QwenConversationParameters()
        self.prompts = QwenIndiaTravelPrompts()
        self.knowledge = QwenIndiaKnowledge()
        
        # Qwen-specific API configuration
        self.api_config = {
            "model": "qwen-7b-chat",
            "timeout": 60,  # Longer timeout for Qwen
            "retry_attempts": 2,
            "rate_limit_delay": 2.0,
            "trust_remote_code": True,  # Required for Qwen
            "device_map": "auto"  # For efficient resource usage
        }
        
        # Qwen-specific features
        self.features = {
            "multi_language": True,  # Qwen supports multiple languages
            "code_generation": True,  # Qwen is good at code
            "reasoning": True,  # Qwen has good reasoning capabilities
            "context_awareness": True,
            "cultural_sensitivity": True
        }
    
    def get_system_prompt(self, domain: IndiaTravelDomain = IndiaTravelDomain.GENERAL) -> str:
        """Get Qwen-optimized system prompt"""
        prompt_map = {
            IndiaTravelDomain.DOMESTIC_FLIGHTS: self.prompts.DOMESTIC_FLIGHT_PROMPT,
            IndiaTravelDomain.HOTELS_RESORTS: self.prompts.HOTEL_PROMPT,
            IndiaTravelDomain.HERITAGE_SITES: self.prompts.HERITAGE_PROMPT,
            IndiaTravelDomain.PILGRIMAGE: self.prompts.HERITAGE_PROMPT,
            IndiaTravelDomain.ADVENTURE: self.prompts.ADVENTURE_PROMPT,
            IndiaTravelDomain.WILDLIFE: self.prompts.ADVENTURE_PROMPT,
            IndiaTravelDomain.GENERAL: self.prompts.MAIN_SYSTEM
        }
        return prompt_map.get(domain, self.prompts.MAIN_SYSTEM)
    
    def get_conversation_config(self) -> Dict[str, Any]:
        """Get Qwen-optimized conversation parameters"""
        return {
            "max_tokens": self.conversation_params.max_tokens,
            "temperature": self.conversation_params.temperature,
            "top_p": self.conversation_params.top_p,
            "top_k": self.conversation_params.top_k,
            "repetition_penalty": self.conversation_params.repetition_penalty,
            "do_sample": self.conversation_params.do_sample
        }
    
    def get_qwen_prompt_format(self, user_message: str, system_prompt: Optional[str] = None) -> str:
        """Format prompt for Qwen 7B Chat model"""
        if system_prompt is None:
            system_prompt = self.prompts.MAIN_SYSTEM
        
        return f"{system_prompt}\n<|im_start|>user\n{user_message}\n<|im_end|>\n<|im_start|>assistant\n"
    
    def get_destinations(self, category: str) -> List[str]:
        """Get destinations by category"""
        return self.knowledge.DESTINATIONS.get(category, [])
    
    def get_state_info(self, state: str) -> str:
        """Get state information"""
        return self.knowledge.STATES.get(state, "Information not available")
    
    def get_seasonal_advice(self, season: str) -> Dict[str, str]:
        """Get seasonal travel advice"""
        return self.knowledge.SEASONS.get(season, {})
    
    def get_festival_info(self, festival: str) -> str:
        """Get festival information"""
        return self.knowledge.FESTIVALS.get(festival, "Festival information not available")
    
    def get_transport_options(self, mode: str) -> List[str]:
        """Get transportation options"""
        return self.knowledge.TRANSPORT.get(mode, [])
    
    def get_cuisine_by_region(self, region: str) -> str:
        """Get cuisine by region"""
        return self.knowledge.CUISINE.get(region, "Cuisine information not available")
    
    def create_sample_conversation(self) -> str:
        """Create a sample conversation for Qwen"""
        return f"""{self.prompts.MAIN_SYSTEM}
{self.prompts.CONVERSATION_STARTER}"""

# Global Qwen configuration instance
qwen_india_config = QwenIndiaTravelConfig()

# Export functions
def get_qwen_config() -> QwenIndiaTravelConfig:
    """Get the global Qwen India travel configuration"""
    return qwen_india_config

def get_qwen_system_prompt(domain: IndiaTravelDomain = IndiaTravelDomain.GENERAL) -> str:
    """Get Qwen-optimized system prompt"""
    return qwen_india_config.get_system_prompt(domain)

def get_qwen_params() -> Dict[str, Any]:
    """Get Qwen-optimized parameters"""
    return qwen_india_config.get_conversation_config()

def format_qwen_prompt(user_message: str, system_prompt: Optional[str] = None) -> str:
    """Format prompt for Qwen 7B Chat"""
    return qwen_india_config.get_qwen_prompt_format(user_message, system_prompt)

def get_indian_destinations(category: str) -> List[str]:
    """Get Indian destinations for Qwen"""
    return qwen_india_config.get_destinations(category)

def get_sample_conversation() -> str:
    """Get sample conversation for Qwen"""
    return qwen_india_config.create_sample_conversation()

# Example usage functions
def create_flight_booking_prompt() -> str:
    """Create a flight booking prompt for Qwen"""
    return format_qwen_prompt(
        "I need to book a flight from Delhi to Mumbai next month. What are my options?",
        get_qwen_system_prompt(IndiaTravelDomain.DOMESTIC_FLIGHTS)
    )

def create_hotel_recommendation_prompt() -> str:
    """Create a hotel recommendation prompt for Qwen"""
    return format_qwen_prompt(
        "I'm looking for a hotel in Jaipur for a heritage tour. Budget is around 5000-8000 INR per night.",
        get_qwen_system_prompt(IndiaTravelDomain.HOTELS_RESORTS)
    )

def create_pilgrimage_planning_prompt() -> str:
    """Create a pilgrimage planning prompt for Qwen"""
    return format_qwen_prompt(
        "I want to plan a pilgrimage tour covering Varanasi, Haridwar, and Rishikesh. How should I plan this?",
        get_qwen_system_prompt(IndiaTravelDomain.PILGRIMAGE)
    )

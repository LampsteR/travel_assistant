"""
India Travel Agent - Conversational AI Agent
Integrates Groq API, travel knowledge, and configuration for intelligent travel assistance.
"""

import json
import re
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
from dataclasses import dataclass, asdict

# Import our modules
from groq_api import GroqTravelAPI
from travel_config import (
    GroqIndiaTravelConfig, 
    IndiaTravelDomain, 
    get_groq_config,
    format_groq_prompt,
    get_groq_system_prompt,
    # Backward compatibility
    get_qwen_config,
    format_qwen_prompt,
    get_qwen_system_prompt
)
from travel_knowledge import (
    GroqIndiaTravelKnowledge,
    TravelCategory,
    BookingType,
    get_travel_knowledge,
    get_destination_info,
    get_booking_tips,
    get_safety_info,
    get_seasonal_tips,
    get_emergency_contacts
)

@dataclass
class ConversationContext:
    """Context for maintaining conversation state optimized for Groq"""
    user_preferences: Dict[str, Any]
    current_topic: str
    conversation_history: List[Dict[str, str]]
    session_start_time: datetime
    last_interaction: datetime
    # Groq-optimized fields
    query_count: int = 0
    response_time: float = 0.0
    preferred_response_format: str = "detailed"

@dataclass
class TravelQuery:
    """Structured travel query optimized for Groq"""
    query_type: str  # destination, booking, safety, general
    destination: Optional[str] = None
    category: Optional[str] = None
    budget: Optional[str] = None
    duration: Optional[str] = None
    season: Optional[str] = None
    booking_type: Optional[str] = None
    # Groq-optimized fields
    urgency: str = "normal"  # normal, urgent, planning
    complexity: str = "simple"  # simple, complex, multi-step

class IndiaTravelAgent:
    """
    Intelligent travel agent for India using Groq API, travel knowledge, and configuration.
    Optimized for fast responses and efficient knowledge integration.
    """
    
    def __init__(self):
        """Initialize the travel agent with all components optimized for Groq"""
        # Initialize components
        self.qwen_api = GroqTravelAPI()
        self.config = get_groq_config()  # Use Groq config
        self.knowledge = get_travel_knowledge()
        
        # Conversation state
        self.context = ConversationContext(
            user_preferences={},
            current_topic="general",
            conversation_history=[],
            session_start_time=datetime.now(),
            last_interaction=datetime.now()
        )
        
        # Groq-optimized query patterns
        self.query_patterns = {
            "destination": [
                r"(?:visit|go to|travel to|explore|see)\s+([a-zA-Z\s]+)",
                r"(?:recommend|suggest)\s+(?:a\s+)?(?:destination|place|city)\s+(?:in|to)\s+([a-zA-Z\s]+)",
                r"([a-zA-Z\s]+)\s+(?:tourism|travel|visit)",
                r"best\s+(?:places|destinations)\s+(?:in|to)\s+([a-zA-Z\s]+)",
                r"(?:what|how)\s+(?:about|is)\s+([a-zA-Z\s]+)"
            ],
            "booking": [
                r"(?:book|reserve|find)\s+(?:a\s+)?(flight|hotel|train|bus)",
                r"(?:how to|how do I)\s+book\s+(?:a\s+)?(flight|hotel|train|bus)",
                r"(?:booking|reservation)\s+(?:for\s+)?(flight|hotel|train|bus)",
                r"(?:where|how)\s+(?:to|can I)\s+(?:book|get)\s+(flight|hotel|train|bus)"
            ],
            "safety": [
                r"(?:safety|safe|security)\s+(?:in|for|at)\s+([a-zA-Z\s]+)",
                r"(?:is\s+)?([a-zA-Z\s]+)\s+(?:safe|dangerous)",
                r"(?:safety\s+)?(?:guidelines|tips|advice)\s+(?:for\s+)?([a-zA-Z\s]+)?",
                r"(?:emergency|help)\s+(?:in|at)\s+([a-zA-Z\s]+)"
            ],
            "seasonal": [
                r"(?:best\s+)?(?:time|season)\s+(?:to\s+)?(?:visit|go to)\s+([a-zA-Z\s]+)",
                r"(?:when\s+)?(?:should I|can I)\s+(?:visit|go to)\s+([a-zA-Z\s]+)",
                r"(?:weather|climate)\s+(?:in|at)\s+([a-zA-Z\s]+)",
                r"(?:monsoon|summer|winter)\s+(?:in|at)\s+([a-zA-Z\s]+)"
            ],
            "budget": [
                r"(?:budget|cost|price|expensive|cheap)\s+(?:for|in|at)\s+([a-zA-Z\s]+)",
                r"(?:how much|cost)\s+(?:does it|to)\s+(?:visit|go to)\s+([a-zA-Z\s]+)",
                r"(?:budget\s+)?(?:friendly|affordable)\s+(?:options|places)\s+(?:in|at)\s+([a-zA-Z\s]+)",
                r"(?:cheap|expensive)\s+(?:places|destinations)\s+(?:in|at)\s+([a-zA-Z\s]+)"
            ],
            "cultural": [
                r"(?:culture|cultural|customs|traditions)\s+(?:in|at)\s+([a-zA-Z\s]+)",
                r"(?:local\s+)?(?:food|cuisine|dishes)\s+(?:in|at)\s+([a-zA-Z\s]+)",
                r"(?:festivals|events)\s+(?:in|at)\s+([a-zA-Z\s]+)",
                r"(?:language|speak)\s+(?:in|at)\s+([a-zA-Z\s]+)"
            ]
        }
    
    def parse_query(self, user_input: str) -> TravelQuery:
        """Parse user input to extract travel query information optimized for Groq"""
        query = TravelQuery(query_type="general")
        
        # Check for destination queries
        for pattern in self.query_patterns["destination"]:
            match = re.search(pattern, user_input.lower())
            if match:
                query.query_type = "destination"
                query.destination = match.group(1).strip()
                break
        
        # Check for booking queries
        for pattern in self.query_patterns["booking"]:
            match = re.search(pattern, user_input.lower())
            if match:
                query.query_type = "booking"
                query.booking_type = match.group(1)
                break
        
        # Check for safety queries
        for pattern in self.query_patterns["safety"]:
            match = re.search(pattern, user_input.lower())
            if match:
                query.query_type = "safety"
                query.destination = match.group(1).strip()
                break
        
        # Check for seasonal queries
        for pattern in self.query_patterns["seasonal"]:
            match = re.search(pattern, user_input.lower())
            if match:
                query.query_type = "seasonal"
                query.destination = match.group(1).strip()
                break
        
        # Check for budget queries
        for pattern in self.query_patterns["budget"]:
            match = re.search(pattern, user_input.lower())
            if match:
                query.query_type = "budget"
                query.destination = match.group(1).strip()
                break
        
        # Check for cultural queries
        for pattern in self.query_patterns["cultural"]:
            match = re.search(pattern, user_input.lower())
            if match:
                query.query_type = "cultural"
                query.destination = match.group(1).strip()
                break
        
        # Determine urgency and complexity
        urgency_keywords = ["urgent", "asap", "immediately", "quickly", "emergency"]
        complexity_keywords = ["plan", "itinerary", "detailed", "comprehensive", "multiple"]
        
        if any(keyword in user_input.lower() for keyword in urgency_keywords):
            query.urgency = "urgent"
        elif any(keyword in user_input.lower() for keyword in complexity_keywords):
            query.complexity = "complex"
        
        return query
    
    def get_relevant_knowledge(self, query: TravelQuery) -> str:
        """Get relevant knowledge based on query type optimized for Groq"""
        knowledge_context = ""
        
        if query.query_type == "destination" and query.destination:
            # Get destination information using Groq-optimized methods
            dest_info = get_destination_info(query.destination)
            if dest_info:
                knowledge_context += f"**Destination Information:**\n"
                knowledge_context += f"Name: {dest_info.name}, State: {dest_info.state}\n"
                knowledge_context += f"Category: {dest_info.category.value}\n"
                knowledge_context += f"Quick Summary: {dest_info.quick_summary}\n"
                knowledge_context += f"Best Time: {', '.join(dest_info.best_time)}\n"
                knowledge_context += f"Duration: {dest_info.duration}\n"
                knowledge_context += f"Budget: {dest_info.budget_range}\n"
                knowledge_context += f"Must-Do Activities: {', '.join(dest_info.must_do)}\n"
                knowledge_context += f"Local Tips: {', '.join(dest_info.local_tips)}\n"
                knowledge_context += f"Safety Rating: {dest_info.safety_rating}/5\n"
                knowledge_context += f"Local Language: {dest_info.local_language}\n"
                knowledge_context += f"Emergency Contacts: {dest_info.emergency_contacts}\n\n"
            else:
                # Try quick lookup for unknown destinations
                quick_info = self.knowledge.get_destination_quick_info(query.destination)
                if quick_info:
                    knowledge_context += f"**Destination Info:** {quick_info}\n\n"
        
        elif query.query_type == "booking" and query.booking_type:
            # Get booking information using Groq-optimized methods
            booking_type = BookingType(query.booking_type)
            booking_info = get_booking_tips(booking_type)
            if booking_info:
                knowledge_context += f"**Booking Information for {booking_type.value.title()}:**\n"
                knowledge_context += f"Platforms: {', '.join(booking_info.platforms)}\n"
                knowledge_context += f"Quick Steps:\n"
                for i, step in enumerate(booking_info.quick_steps, 1):
                    knowledge_context += f"{i}. {step}\n"
                knowledge_context += f"Best Practices:\n"
                for practice in booking_info.best_practices[:3]:  # Limit for Groq
                    knowledge_context += f"- {practice}\n"
                knowledge_context += f"Common Mistakes to Avoid:\n"
                for mistake in booking_info.common_mistakes[:2]:  # Limit for Groq
                    knowledge_context += f"- {mistake}\n"
                knowledge_context += f"Cancellation Policy: {booking_info.cancellation_policy}\n\n"
        
        elif query.query_type == "safety":
            # Get safety information using Groq-optimized methods
            safety_info = get_safety_info("general")
            if safety_info:
                knowledge_context += f"**Safety Guidelines:**\n"
                knowledge_context += f"Priority Tips:\n"
                for tip in safety_info.priority_tips:
                    knowledge_context += f"- {tip}\n"
                knowledge_context += f"Quick Safety Checklist:\n"
                for item in safety_info.quick_checklist:
                    knowledge_context += f"- {item}\n"
                knowledge_context += f"Emergency Numbers: {', '.join(safety_info.emergency_numbers)}\n\n"
        
        elif query.query_type == "seasonal":
            # Get seasonal information using Groq-optimized methods
            current_month = datetime.now().month
            if current_month in [3, 4, 5, 6]:
                season = "summer"
            elif current_month in [7, 8, 9]:
                season = "monsoon"
            else:
                season = "winter"
            
            seasonal_info = get_seasonal_tips(season)
            if seasonal_info:
                knowledge_context += f"**Seasonal Information ({season.title()}):**\n"
                knowledge_context += f"Months: {', '.join(seasonal_info['months'])}\n"
                knowledge_context += f"Temperature Range: {seasonal_info['temperature_range']}\n"
                knowledge_context += f"Best Destinations: {', '.join(seasonal_info['best_destinations'][:3])}\n"
                knowledge_context += f"Avoid Destinations: {', '.join(seasonal_info['avoid_destinations'][:2])}\n"
                knowledge_context += f"Packing Essentials: {', '.join(seasonal_info['packing_tips'][:3])}\n"
                knowledge_context += f"Health Precautions: {', '.join(seasonal_info['health_precautions'][:2])}\n\n"
        
        elif query.query_type == "cultural":
            # Get cultural information
            if query.destination:
                dest_info = get_destination_info(query.destination)
                if dest_info:
                    knowledge_context += f"**Cultural Information for {dest_info.name}:**\n"
                    knowledge_context += f"Local Language: {dest_info.local_language}\n"
                    knowledge_context += f"Local Tips: {', '.join(dest_info.local_tips)}\n"
                    knowledge_context += f"Must-Do Activities: {', '.join(dest_info.must_do)}\n\n"
        
        # Add emergency contacts
        emergency_contacts = get_emergency_contacts()
        knowledge_context += f"**Emergency Contacts:**\n"
        for service, number in emergency_contacts.items():
            knowledge_context += f"{service.title()}: {number}\n"
        
        return knowledge_context
    
    def create_enhanced_prompt(self, user_input: str, query: TravelQuery) -> str:
        """Create an enhanced prompt with context and knowledge optimized for Groq"""
        # Get relevant knowledge
        knowledge_context = self.get_relevant_knowledge(query)
        
        # Determine appropriate system prompt based on query type
        if query.query_type == "booking":
            system_prompt = get_groq_system_prompt(IndiaTravelDomain.DOMESTIC_FLIGHTS)
        elif query.query_type == "destination":
            system_prompt = get_groq_system_prompt(IndiaTravelDomain.HERITAGE_SITES)
        elif query.query_type == "safety":
            system_prompt = get_groq_system_prompt(IndiaTravelDomain.GENERAL)
        elif query.query_type == "cultural":
            system_prompt = get_groq_system_prompt(IndiaTravelDomain.CULTURAL_EXPERIENCES)
        else:
            system_prompt = get_groq_system_prompt(IndiaTravelDomain.GENERAL)
        
        # Create enhanced user message optimized for Groq
        enhanced_message = f"""
User Query: {user_input}

Relevant Travel Knowledge:
{knowledge_context}

Please provide a helpful, informative response based on the above knowledge and context. 
Be conversational, culturally sensitive, and provide practical advice for Indian travel.
Focus on actionable recommendations and specific details.
"""
        
        # Format for Groq using the optimized prompt formatting
        return format_groq_prompt(enhanced_message.strip(), system_prompt)
    
    def chat(self, user_input: str) -> str:
        """Main chat method for the travel agent optimized for Groq"""
        try:
            # Update context
            self.context.last_interaction = datetime.now()
            self.context.query_count += 1
            self.context.conversation_history.append({
                "user": user_input,
                "timestamp": datetime.now().isoformat()
            })
            
            # Parse the query
            query = self.parse_query(user_input)
            
            # Create enhanced prompt
            enhanced_prompt = self.create_enhanced_prompt(user_input, query)
            
            # Get response from Groq API
            start_time = datetime.now()
            response = self.qwen_api.chat(enhanced_prompt)
            end_time = datetime.now()
            
            # Calculate response time
            self.context.response_time = (end_time - start_time).total_seconds()
            
            if response:
                # Update conversation history
                self.context.conversation_history.append({
                    "assistant": response,
                    "timestamp": datetime.now().isoformat(),
                    "response_time": self.context.response_time
                })
                
                return response
            else:
                return "I apologize, but I'm having trouble processing your request right now. Please try again in a moment."
                
        except Exception as e:
            print(f"Error in chat: {e}")
            return "I apologize, but I encountered an error. Please try again."
    
    def get_conversation_summary(self) -> Dict[str, Any]:
        """Get a summary of the conversation session optimized for Groq"""
        return {
            "session_duration": (datetime.now() - self.context.session_start_time).total_seconds(),
            "total_interactions": self.context.query_count,
            "current_topic": self.context.current_topic,
            "user_preferences": self.context.user_preferences,
            "last_interaction": self.context.last_interaction.isoformat(),
            "average_response_time": self.context.response_time,
            "preferred_response_format": self.context.preferred_response_format
        }
    
    def reset_conversation(self):
        """Reset the conversation context"""
        self.context = ConversationContext(
            user_preferences={},
            current_topic="general",
            conversation_history=[],
            session_start_time=datetime.now(),
            last_interaction=datetime.now(),
            query_count=0,
            response_time=0.0,
            preferred_response_format="detailed"
        )

def main():
    """Main function to run the travel agent optimized for Groq"""
    print("🌏 Welcome to India Travel Agent!")
    print("I'm here to help you plan your perfect trip to India.")
    print("Ask me about destinations, bookings, safety, seasonal advice, and more!")
    print("Type 'quit' to exit.\n")
    
    # Initialize the agent
    agent = IndiaTravelAgent()
    
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            # Check for quit command
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("\nThank you for using India Travel Agent! Have a wonderful trip! 🙏")
                break
            
            # Skip empty input
            if not user_input:
                continue
            
            # Get response from agent
            response = agent.chat(user_input)
            print(f"\nTravel Agent: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\nThank you for using India Travel Agent! Have a wonderful trip! 🙏")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            print("Please try again.\n")

if __name__ == "__main__":
    main()

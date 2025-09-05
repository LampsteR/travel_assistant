"""
Demo script to showcase the India Travel Agent capabilities
"""

from main import IndiaTravelAgent
import time

def run_demo():
    """Run a demonstration of the travel agent"""
    print("�� India Travel Agent Demo")
    print("=" * 50)
    
    # Initialize agent
    agent = IndiaTravelAgent()
    
    # Demo queries
    demo_queries = [
        "I want to visit Varanasi. What should I know?",
        "How do I book a flight from Delhi to Mumbai?",
        "Is it safe to travel to Ladakh?",
        "What's the best time to visit Kerala?",
        "Can you recommend budget-friendly destinations in Rajasthan?",
        "What are the emergency numbers I should know?",
        "Tell me about the local customs in India",
        "I'm planning a trip in summer. Where should I go?"
    ]
    
    for i, query in enumerate(demo_queries, 1):
        print(f"\n{i}. Query: {query}")
        print("-" * 30)
        
        # Get response
        response = agent.chat(query)
        print(f"Response: {response}")
        
        # Small delay for readability
        time.sleep(1)
    
    # Show conversation summary
    print("\n" + "=" * 50)
    print("Conversation Summary:")
    summary = agent.get_conversation_summary()
    for key, value in summary.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

if __name__ == "__main__":
    run_demo()

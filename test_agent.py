from agent.agent import FinancialAgent

print("=" * 60)
print("Testing Financial Agent with Tools")
print("=" * 60)

# Initialize agent
agent = FinancialAgent()

# Test cases
test_questions = [
    "What is the current price of Apple stock?",
    "Tell me about Tesla's fundamentals",
    "What's the latest news about Microsoft?",
    "Compare Apple and Microsoft stocks",
    "What is a P/E ratio?",  # This shouldn't need tools
]

for i, question in enumerate(test_questions, 1):
    print(f"\n{'='*60}")
    print(f"Test {i}: {question}")
    print('='*60)
    
    response = agent.chat(question)
    print(f"\nAgent Response:\n{response}\n")
    
    print(f"Chat history length: {agent.get_history_length()}")

print("\n" + "=" * 60)
print("Testing context awareness...")
print("=" * 60)

# Test context awareness
agent.clear_history()

print("\nFirst question: What is the price of Tesla stock?")
response1 = agent.chat("What is the price of Tesla stock?")
print(f"Response: {response1}\n")

print("\nFollow-up: What about its P/E ratio?")
response2 = agent.chat("What about its P/E ratio?")  # Should understand "its" refers to Tesla
print(f"Response: {response2}\n")

print("\n" + "=" * 60)
print("All agent tests completed! ✅")
print("=" * 60)
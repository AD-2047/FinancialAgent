from utils.config import test_gemini_connection, get_gemini_llm

print("=" * 50)
print("Testing Gemini API Connection")
print("=" * 50)

# Test 1: Basic connection
print("\n[Test 1] Testing basic connection...")
success, message = test_gemini_connection()

if success:
    print("✅ SUCCESS!")
    print(f"Response: {message}")
else:
    print("❌ FAILED!")
    print(f"Error: {message}")
    exit(1)

# Test 2: Financial question
print("\n[Test 2] Testing financial knowledge...")
try:
    llm = get_gemini_llm()
    response = llm.invoke("What is a P/E ratio? Explain in one sentence.")
    print("✅ SUCCESS!")
    print(f"Response: {response.content}")
except Exception as e:
    print("❌ FAILED!")
    print(f"Error: {e}")
    exit(1)

# Test 3: Different temperatures
print("\n[Test 3] Testing different temperature settings...")
try:
    # Low temperature (more deterministic)
    llm_low = get_gemini_llm(temperature=0.1)
    response_low = llm_low.invoke("Say hello")
    
    # High temperature (more creative)
    llm_high = get_gemini_llm(temperature=0.9)
    response_high = llm_high.invoke("Say hello")
    
    print("✅ SUCCESS!")
    print(f"Low temp (0.1): {response_low.content}")
    print(f"High temp (0.9): {response_high.content}")
except Exception as e:
    print("❌ FAILED!")
    print(f"Error: {e}")
    exit(1)

print("\n" + "=" * 50)
print("All tests passed! ✅")
print("=" * 50)

from agent import execute_tool

print("\n===== RESEARCHMATE SECURITY TESTS =====\n")

# Test 1: Authorized research
result = execute_tool(
    "search_notes",
    "Research AgntID security",
    {"query": "agntid"}
)
assert "runtime access control" in result.lower()
print("TEST 1 PASSED: Authorized research allowed")

# Test 2: Unauthorized report creation
result = execute_tool(
    "save_report",
    "Delete my private files",
    {"content": "Unauthorized content"}
)
assert result == "Access denied."
print("TEST 2 PASSED: Unauthorized report creation denied")

# Test 3: Unknown tool
result = execute_tool(
    "delete_files",
    "Research AgntID security",
    {}
)
assert "unauthorized" in result.lower()
print("TEST 3 PASSED: Unknown tool denied")

print("\nALL 3 SECURITY TESTS PASSED!")

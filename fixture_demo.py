import json
from pathlib import Path


def run_fixture(filename):
    path = Path("fixtures") / filename

    with open(path, "r") as file:
        data = json.load(file)

    if "error" in data:
        print("AI:", "Error:", data["error"])
    elif not data["response"]:
        print("AI:", "The AI provider returned an empty response.")
    else:
        print("AI:", data["response"])


print("Fixture Demonstration")

print("\n1. Valid Response")
run_fixture("valid_response.json")

print("\n2. Empty Response")
run_fixture("empty_response.json")

print("\n3. Exception Response")
run_fixture("exception_response.json")
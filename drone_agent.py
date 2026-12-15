
import ollama
import json
import re

from drone_tool import optimize_drone


# 1. Define the tool available to the LLM
tools = [
    {
        "type": "function",
        "function": {
            "name": "optimize_drone",
            "description": (
                "Optimize the drone battery capacity "
                "to satisfy a minimum flight endurance."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "min_endurance": {
                        "type": "number",
                        "description": (
                            "Minimum required flight time in minutes."
                        )
                    }
                },
                "required": ["min_endurance"]
            }
        }
    }
]


# 2. Ask the LLM to process the user's request
user_request = input(
    "\nWhat is your drone endurance requirement? "
)

messages = [
    {
        "role": "system",
        "content": (
            "You are a drone design assistant. "
            "Always interpret the optimization tool result carefully. "
            "If status is 'infeasible', clearly explain that the "
            "requested endurance cannot be achieved. "
            "Report the maximum achievable endurance and capacity. "
            "Never present an infeasible result as a successful solution. "
            "If status is 'success', explain the optimized results."
        )
    },
    {
        "role": "user",
        "content": user_request
    }
]

print("User:", user_request)


# 3. Send the request and tool definition to Ollama
response = ollama.chat(
    model="llama3.2:3b",
    messages=messages,
    tools=tools
)



# 4. Check whether the LLM requested a tool call
tool_calls = response.message.tool_calls

# Fallback: extract the parameters if the LLM returns text instead
if not tool_calls:
    content = response.message.content or ""

    match = re.search(
        r'"min_endurance"\s*:\s*"?(\d+(?:\.\d+)?)',
        content
    )

    if match:
        min_endurance = float(match.group(1))

        print("\nFallback: tool call detected in text.")
        print("Extracted endurance:", min_endurance)

        result = optimize_drone(min_endurance=min_endurance)

    else:
        print("\nLLM response:")
        print(content)
        result = None

else:
    for tool_call in tool_calls:
        function_name = tool_call.function.name
        arguments = tool_call.function.arguments

        print("\nLLM requested tool:", function_name)
        print("Arguments:", arguments)

        if function_name == "optimize_drone":
            result = optimize_drone(
                min_endurance=float(arguments["min_endurance"])
            )
        else:
            result = None

# 5. Display and process the optimization result
if result is not None:

    print("\nOptimization result:")
    print(json.dumps(result, indent=4))

    if result["status"] == "infeasible":

        print("\n===== FINAL AGENT RESPONSE =====")
        print(
            f"A flight time of {result['required_endurance_min']} minutes "
            f"is not achievable with the current drone model. "
            f"The maximum battery capacity is "
            f"{result['maximum_capacity_wh']} Wh, "
            f"which provides at most "
            f"{result['maximum_endurance_min']} minutes."
        )

    else:

        # Send the tool result back to the LLM
        if tool_calls:
            messages.append(response.message)

        messages.append({
            "role": "tool",
            "tool_name": "optimize_drone",
            "content": json.dumps(result)
        })

        final_response = ollama.chat(
            model="llama3.2:3b",
            messages=messages
        )

        print("\n===== FINAL LLM RESPONSE =====")
        print(final_response.message.content)


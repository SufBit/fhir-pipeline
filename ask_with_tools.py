from ollama import chat                              # existing
from tools import list_patients, count_patients      # existing (add count_patients if missing)

messages = [{"role": "user", "content": "How many patients are there?"}]    # existing

response = chat(model="qwen3:0.6b", messages=messages, tools=[list_patients, count_patients])   # existing

# --- new block starts here ---
available = {"list_patients": list_patients, "count_patients": count_patients}

messages.append(response.message)

for call in response.message.tool_calls or []:
    function = available[call.function.name]
    result = function(**call.function.arguments)
    messages.append({"role": "tool", "tool_name": call.function.name, "content": str(result)})

final = chat(model="qwen3:0.6b", messages=messages, tools=[list_patients, count_patients])
print(final.message.content)
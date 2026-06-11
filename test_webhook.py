import requests


user_message = "Can you help to with 1 tech news?"

request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/0a8b4a31-9950-4096-aa9f-3d6dd2178f2e"

response = requests.post(url, json=request_message)

print(response.status_code)

data = response.json()

if isinstance(data, list) and data:
	first = data[0]
	if isinstance(first, dict) and "output" in first:
		print(first["output"])
	else:
		print(first)
elif isinstance(data, dict):
	print(data.get("output", data))
else:
	print(data)
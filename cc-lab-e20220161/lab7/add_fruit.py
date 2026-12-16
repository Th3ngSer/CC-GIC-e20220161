
import json
import requests

url = 'https://ynj6zsz0n6.execute-api.us-east-1.amazonaws.com/v1'

new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour'
}

final_url = f'{url}/fruit'

# Display the payload
print("POST request payload:")
print(json.dumps(new_fruit, indent=4))

# Insert fruit
response = requests.post(final_url, json=new_fruit)

print("\nPOST response:")
print("Status:", response.status_code)
print(json.dumps(response.json(), indent=4))

# Retrieve the fruit
final_url = f'{url}/fruit/Grapes'

response = requests.get(
    final_url,
    params={'color': 'Green'}
)

print("\nGET response:")
print("Status:", response.status_code)
print(json.dumps(response.json(), indent=4))

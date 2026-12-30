import requests

base_url = "https://pokeapi.co/api/v2"

def get_pokemon_data(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print(f"Name: {data['name'].capitalize()}")     #Beautification...:)
        print("ID:", data['id'])
        print("Height:", data['height'])
        print("Weight:", data['weight'])
    else:
        print(f"Failed to retrieve data for {name}.\nStatus code: {response.status_code} \nResponse: {response.text}")

pokemon_name = input("Enter the name of the Pokemon: ")
pokemon_name = pokemon_name.lower() # Convert to lowercase to match API requirements
get_pokemon_data(pokemon_name)
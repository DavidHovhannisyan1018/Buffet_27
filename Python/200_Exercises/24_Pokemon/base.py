import requests

#pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu").json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer
pokemon=input("What pokemon would you want to learn about: ")
data = requests.get("https://pokeapi.co/api/v2/pokemon/"+pokemon).json()

print(data["name"])
print("An ability of this pokemon is "+data["abilities"][0]["ability"]["name"])
print("The height of this pokemon is "+str(data["height"]))
print("The weight of this pokemon is "+str(data["weight"]))
print("The base experience of this pokemon is "+str(data["base_experience"]))
print("The ID of this pokemon is "+str(data["id"]))
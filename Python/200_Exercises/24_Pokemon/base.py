import requests

choice = input("What pokemon do you want to learn about? ")

link = "https://pokeapi.co/api/v2/pokemon/"+str(choice)
pokemon = requests.get(link).json()
print(pokemon["name"])
print("Some facts about " + choice )
print(choice +"'s base experience is " + str(pokemon["base_experience"]))
print(choice +"'s ID number is " + str(pokemon["id"]))
print(choice +"'s weight is " + str(pokemon["weight"]))
print(choice +"'s height is " + str(pokemon["height"]))
print(choice +"'s type is " + str(pokemon["types"][0]["type"]["name"]))

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer



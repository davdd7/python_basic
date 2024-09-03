# TODO здесь писать код
import requests
import json


def pilot_info(pilot):
    new_pilot_info = dict()
    needed_keys_pilot = ['height', 'mass', 'name']

    for pilot_keys, pilot_values in pilot.items():
        if pilot_keys in needed_keys_pilot:
            new_pilot_info[pilot_keys] = pilot_values

        if pilot_keys == 'homeworld':
            new_pilot_info['homeworld_url'] = pilot_values
            new_pilot_info['homeworld'] = json.loads((requests.get(
                pilot_values + '/')).text)['result']['properties']['name']
    return new_pilot_info


ship_req = requests.get("https://www.swapi.tech/api/starships/12/")
data = json.loads(ship_req.text)['result']['properties']
new_data = dict()
needed_keys_starship = ['starship_class', 'max_atmosphering_speed']
new_data['ship_name'] = data['name']

for i_key, i_value in data.items():

    if i_key in needed_keys_starship:
        new_data[i_key] = i_value
    if i_key == 'pilots':
        new_data[i_key] = list()

        for pilot_url_index, pilot_url_value in enumerate(i_value):
            pilot_data = json.loads((requests.get(pilot_url_value + '/')).text)['result']['properties']
            new_data[i_key].append(pilot_info(pilot_data))

with open('x_wing_ship.json', 'w') as file:
    json.dump(new_data, file, indent=4)

with open('x_wing_ship.json', 'r') as file:
    json_file_info = json.load(file)

print(json_file_info)






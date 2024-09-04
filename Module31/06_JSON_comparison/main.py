# TODO здесь писать код
import json
from typing import Dict


def json_walking(json_file: Dict, needed_data: str, res: Dict) -> None:

    for i_key, i_val in json_file.items():
        if i_key == needed_data:
            # print('найден', i_key)
            # print(i_val)
            # print(type(i_val))
            # print(type(i_key))
            res[i_key] = i_val
        if isinstance(i_val, dict):
            json_walking(i_val, needed_data, res)
        if isinstance(i_val, list):
            for elem in i_val:
                json_walking(elem, needed_data, res)


if __name__ == '__main__':
    try:
        diff_list = ['services', 'staff', 'datetime', 'status', 'title', 'online']
        result_new_json = dict()
        result_old_json = dict()
        result = dict()

        with open('json_new.json', 'r', encoding='utf-8') as file_new_json:
            new_json_data = json.load(file_new_json)
            with open('json_old.json', 'r', encoding='utf-8') as file_old_json:
                old_json_data = json.load(file_old_json)

                for i_values in diff_list:
                    json_walking(new_json_data, i_values, result_new_json)
                    json_walking(old_json_data, i_values, result_old_json)
                    if result_new_json[i_values] != result_old_json[i_values]:
                        result[i_values] = result_new_json[i_values]

        print(result_old_json)
        print(result_new_json)
        print(result)

    except FileNotFoundError as exc:
        print(exc)
    except Exception as exc:
        print(exc)

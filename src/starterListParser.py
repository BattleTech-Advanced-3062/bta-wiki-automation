import os
import math
import sys
import json
import csv
from pprint import pp
import genUtilities
from settings import *
                                                            
def process_list_files(directories):
    list_dict = {}
    excluded_files = {}

    for directory in directories:
        for root, _, files in os.walk(directory):
            for file in files:
                if (
                    file.startswith("Starter")
                    and file.lower().endswith(".json")
                    and file not in excluded_files
                ):
                    file_path = os.path.join(root, file)
                    pp(file_path)
                    list_entry = parse_list_json(file_path)
                    #pp(ability_entry)
                    #pp(list_entry)
                    #list_dict.update(list_entry)

    #pp(list_dict)
    return list_dict

def parse_list_json(file_path):
    #pp(file_path)
    with open(file_path, 'r') as file:
        data = json.load(file)
        pp(data)
    #return {ability_id: ability_entry }

    #return {list_id: {list_name : items}}

if __name__ == "__main__":
    processed_list = process_list_files(starter_list)
    #pp(processed_list)
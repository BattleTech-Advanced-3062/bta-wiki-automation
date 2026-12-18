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
                    #pp(file_path)
                    list_entry = parse_list_json(file_path)
                    #pp(ability_entry)
                    #pp(list_entry)
                    list_dict.update(list_entry)

    #pp(list_dict)
    return list_dict

def parse_list_json(file_path):
    #pp(file_path)
    with open(file_path, 'r') as file:
        data = json.load(file)
    #pp(data)
    target_id = data.get("TargetID")

    results = {}
    for instruction in data.get("Instructions", []):
        value = instruction.get("Value", {})
        option_id = value.get("ID")

        starting_system = next(
            (c["ConstantValue"]
             for c in value.get("DifficultyConstants", [])
             if c.get("ConstantName") == "StartingSystems"),
            None,
        )

        results[option_id] = {
            "target_id": target_id,
            "name": value.get("Name"),
            "starting_system": starting_system,
        }

        collection_list = next(
            (c["ConstantValue"]
             for c in value.get("DifficultyConstants", [])
             if c.get("ConstantName") == "StartingRandomMechLists"),
            None,
        )
        collection_list = collection_list.replace("_", "")
    
    list_name = value.get("Name")
    list_id = option_id.replace("diff_", "")
    if "BTA_Starters_Base" in file_path:
        faction_info = faction_lookup[list_id]
    else:
        faction_info = "N/A"
    #pp(faction_info)
    dropship = data.get("DropShipName")
    list_entry = {
        "path": file_path,
        "id": list_id,
        "name": list_name,
        "faction_info": faction_info,
        "starting_system": starting_system,
        "dropship": dropship,
        "collection_list": collection_list
    }    
    #pp(list_entry)
    return {list_name: list_entry }

    #return {list_id: {list_name : items}}

if __name__ == "__main__":
    processed_list = process_list_files(starter_list)
    pp(processed_list)
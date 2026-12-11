import os
import math
import sys
import json
from pprint import pp
import genUtilities
from settings import *


def process_dropship_files(directories):
    dropship_dict = {}
    for directory in directories:
        for root, _, files in os.walk(directory):
            for file in files:
                if file.endswith(".json"):
                    file_path = os.path.join(root, file)
                    #pp(file_path)
                    dropship_entry = parse_dropship_json(file_path)
                    #pp(dropship_entry)
                    dropship_dict.update(dropship_entry)
    
    #pp(dropship_dict)
    return dropship_dict

def parse_dropship_json(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    #pp(data)
    dropship_ID = data.get("Description", {}).get("Id", "")
    dropship_name = data.get("Description", {}).get("Name", "")
    description = data.get("Description", {}).get("LongDescription", "")
    description = genUtilities.strip_color_tags(description)
    purchase_cost = data.get("Costs", {}).get("purchase", "")
    upkeep_cost = data.get("Costs", {}).get("upkeep", "")
    base_berths = data.get("Berths", {}).get("BasePilots", )
    max_berths = data.get("Berths", {}).get("MaxPilots", )
    hangar_bays = data.get("HangarBays", []) # More shit goes here
    by_id = {bay["bayId"]: bay for bay in hangar_bays}
    initial_mech_count = by_id["BASE_HANGER"]["baseBays"]    
    initial_vic_count     = by_id["vehicle_bays"]["baseBays"] 
    max_mech_count = by_id["BASE_HANGER"]["baseBays"]    
    max_vic_count     = by_id["vehicle_bays"]["baseBays"] 
    initial_unit_count = initial_mech_count + initial_vic_count
    max_unit_count = max_mech_count + max_vic_count
    base_deploy_tonnage = data.get("DropBays", {}).get("baseTonnage", )
    max_deploy_tonnage = data.get("DropBays", {}).get("maxTonnage", )
    upgrades = data.get("Upgrades", [])
    upgrades_by_system = {
        system["systemId"]: {
            "category": category["categoryId"],
            "header": system["headerText"],
            "innate": system.get("innateUpgrades", []),
            "optional": system.get("optionalUpgrades", []),
        }
        for category in upgrades
        for system in category.get("systems", [])
    }
    innate = upgrades_by_system.get("ship_info", {}).get("innate", [])
    historyID = innate[0] if innate else None    
    history_file_contents = genUtilities.load_history_file(file_path, historyID)
    history = history_file_contents.get("Description").get("Details")
    #pp(history_file)
    #history = 
    icon = data.get("Description", {}).get("Icon", "")
    dropship_details = {
        "path": file_path,
        "dropship_ID": dropship_ID,
        "name": dropship_name,
        "description": description,
        "purchase_cost": purchase_cost,
        "upkeep_cost": upkeep_cost,
        "base_berths": base_berths,
        "max_berths": max_berths,
        "initial_unit_count": initial_unit_count,
        "max_unit_count": max_unit_count,
        "base_deploy_tonnage": base_deploy_tonnage,
        "max_deploy_tonnage": max_deploy_tonnage,
        "history": history
    }
    return {dropship_name: dropship_details }

if __name__ == "__main__":
    processed_list = process_dropship_files(dropship_dir_list)
    #pp(processed_list)
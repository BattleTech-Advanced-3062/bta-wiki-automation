import os
import math
import sys
import json
from pprint import pp
import genUtilities
from settings import *

dropship_dir_list = [bta_dir + "BT Advanced Dropships/dropshipdefs/"]
dropshipupgrade_dir_list = [bta_dir + "BT Advanced Dropship/upgradedefs/"]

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
    
    return dropship_dict

def parse_dropship_json(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    dropship_ID = data.get("Description", {}).get("Id", "unknown")
    dropship_name = data.get("Description", {}).get("Name", "unknown")
    description = data.get("Description", {}).get("LongDescription", "unknown")
    description = genUtilities.strip_color_tags(details)
    purchase_cost = data.get("Costs", {}).get("purchase", "unknown")
    upkeep_cost = data.get("Costs", {}).get("upkeep", "unknown")
    base_berths = data.get("Berths", {}).get("BasePilots", unknown)
    max_berths = data.get("Berths", {}).get("MaxPilots", unknown)
    hangar_bays = data.get("HangarBays", {}) # More shit goes here
    hangar_bays = data.get("HangarBays", {}) # More shit goes here
    initial_mech_count = data.get() # figure out data mapping for BASE_HANGER
    initial_vic_count = data.get() # figure out data mapping for vehicle_bays
    initial_unit_count = # initial_mech_count + initial_vic_count
    max_mech_count = data.get() # figure out data mapping for BASE_HANGER
    max_vic_count = data.get() # figure out data mapping for vehicle_bays
    max_unit_count = # max_mech_count + max_vic_count
    base_deploy_tonnage = data.get("DropBays", {}).get("baseTonnage", unknown)
    max_deploy_tonnage = data.get("DropBays", {}).get("maxTonnage", unknown)
    history = data.get() # get history from Upgrades
    upgrades = data.get("Upgrades", {})
    icon = data.get("Description", {}).get("Icon", "unknown")
    dropship_details = {
        "path": file_path,
        "dropship_ID": dropship_ID,
        "name": dropship_name,
        "details": details,
        "icon": icon
    }
    return {dropship_name: dropship_detials }
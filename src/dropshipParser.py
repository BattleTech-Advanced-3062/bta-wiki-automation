import os
import math
import sys
import json
from pprint import pp
import genUtilities
from settings import *
from pathlib import Path
from collections import Counter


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

    dropship_ID = data.get("Description", {}).get("Id", "")
    dropship_name = data.get("Description", {}).get("Name", "")
    description = data.get("Description", {}).get("LongDescription", "")
    description = genUtilities.strip_color_tags(description)
    purchase_cost = data.get("Costs", {}).get("purchase", "")
    upkeep_cost = data.get("Costs", {}).get("upkeep", "")
    base_berths = data.get("Berths", {}).get("BasePilots", )
    max_berths = data.get("Berths", {}).get("MaxPilots", )
    hangar_bays = data.get("HangarBays", []) 
    # i hate data structures
    by_id = {bay["bayId"]: bay for bay in hangar_bays}
    initial_mech_count = by_id["BASE_HANGER"]["baseBays"]    
    initial_vic_count     = by_id["vehicle_bays"]["baseBays"] 
    max_mech_count = by_id["BASE_HANGER"]["maxBays"]    
    max_vic_count     = by_id["vehicle_bays"]["maxBays"] 
    max_mech_count = f"{max_mech_count}<sup>†</sup>" if "dosojin" in file_path else max_mech_count
    max_vic_count = f"{max_vic_count}<sup>†</sup>" if "dosojin" in file_path else max_vic_count
    initial_unit_count = initial_mech_count + initial_vic_count
    max_unit_count = max_mech_count + max_vic_count
    slots = data.get("DropBays", {}).get("slots", [])
    formatted_slots = format_slots(slots)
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
    cleaned_history = genUtilities.strip_color_tags(history)
    built_upgrades = build_upgrade_tree(upgrades)
    asterisk = "<b>†</b>: Upgrades force you to choose between mech or vehicle maximums" if "dosojin" in file_path else ""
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
        "initial_mech_count": initial_mech_count,
        "max_mech_count": max_mech_count,
        "initial_vic_count": initial_vic_count,
        "max_vic_count": max_vic_count,
        "initial_unit_count": initial_unit_count,
        "max_unit_count": max_unit_count,
        "base_deploy_tonnage": base_deploy_tonnage,
        "max_deploy_tonnage": max_deploy_tonnage,
        "slots": formatted_slots,
        "upgrades": built_upgrades,
        "asterisk": asterisk,
        "history": cleaned_history
    }
    return {dropship_name: dropship_details }

def build_upgrade_tree(categories):
    result = []
    for category in categories:
        systems = []
        for system in category.get("systems", []):
            upgrades = []
            for key, innate in (("innateUpgrades", True), ("optionalUpgrades", False)):
                for upgrade_id in system.get(key, []):
                    upgrade_file = load_upgrade_file(upgrade_id, dropshipupgrade_dir_list) or {}
                    
                    upgrade_name = upgrade_file.get("Description", {}).get("Name", "")
                    upgrade_details = upgrade_file.get("Description", {}).get("Details", "")
                    cleaned_details = genUtilities.strip_color_tags(upgrade_details)
                    upgrade_stats = upgrade_file.get("Description", {}).get("Stats", [])
                    upgrades.append({
                        "id": upgrade_id,  
                        "name": upgrade_name,
                        "details": cleaned_details,        
                        "innate": innate,
                    })
            if upgrades:
                systems.append({"name": system["headerText"], "upgrades": upgrades})
        if systems:
            result.append({"name": category["headerText"], "systems": systems})
    return result

def load_upgrade_file(upgrade_id, dirs):

    if isinstance(dirs, (str, Path)):
        dirs = [dirs]

    for folder in dirs:
        for path in Path(folder).rglob(f"{upgrade_id}.json"):
            try:
                with open(path, encoding="utf-8-sig") as f:
                    return json.load(f)
            except json.JSONDecodeError as e:
                print(f"Invalid JSON in {path}: {e}")
                return None

    print(f"No file found for {upgrade_id}")
    return None

def format_slots(slots: list[list[str]]) -> str:

    counts = Counter(slot for row in slots for slot in row)

    lines = []

    if counts["default_mech_tank_slot"]:
        lines.append(f"Dual Purpose Slots: {counts['default_mech_tank_slot']}")

    if counts["default_mech_slot"]:
        lines.append(f"Mech Slots: {counts['default_mech_slot']}")

    if counts["default_tank_slot"]:
        lines.append(f"Tank Slots: {counts['default_tank_slot']}")

    return "\n".join(lines)

if __name__ == "__main__":
    processed_list = process_dropship_files(dropship_dir_list)
    #pp(processed_list)
import os
import math
import sys
import json
import csv
from pprint import pp
import genUtilities
from settings import *
                                                            
def process_collection_files(directories):
    collection_dict = {}
    excluded_files = {}

    for directory in directories:
        for root, _, files in os.walk(directory):
            for file in files:
                if (
                    file.startswith("itemCollection")
                    and file.lower().endswith(".csv")
                    and file not in excluded_files
                ):
                    file_path = os.path.join(root, file)
                    collection_dict.update(parse_collection_csv(file_path))

    pp(collection_dict)
    return collection_dict

def parse_collection_csv(file_path):
    """Return {collection_id: {"items": [ids]}} for one itemCollection CSV."""
    #pp(file_path)
    with open(file_path, "r", newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)

        header = next(reader, None)
        if not header or not header[0].strip():
            return {}
        collection_id = header[0].strip()

        items = [
            row[0].strip()
            for row in reader
            if row and row[0].strip()
        ]

        for index, item in enumerate(items):
            items[index] = genUtilities.get_display_name(item)
        for index, item in enumerate(items):
            #pp(item)
            items[index] = '#'.join(item.rsplit(' ', 1)) + '|' + item
        
        collection_name = " ".join(collection_id.rsplit("_", 2)[1:])
        collection_id = collection_id.replace("_", "")
        #pp(collection_id)    
        #pp(items)

    return {collection_id: {collection_name : items}}

if __name__ == "__main__":
    processed_list = process_collection_files(starter_collection_list)
    #pp(processed_list)
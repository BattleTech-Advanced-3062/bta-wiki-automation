from jinja2 import Environment, FileSystemLoader
import os
import json
import requests
import starterListParser
import genUtilities
from pprint import pp
from settings import *

template = environment.get_template("factionStarterList.tpl")
if os.getenv("WIKI_USER") and os.getenv("WIKI_PASS"):
    session, csrf_token = genUtilities.create_wiki_session()()

def render_starterList(entries):
    theme_dict, base_dict, other = {}, {}, {}

    for entry in entries.values():
        entry["templates"] = [
            "{{Template:" + c + "}}" for c in entry["collection_list"].split(",")
        ]

    for key, entry in entries.items():
        path = entry["path"]
        if "BTA_Starters_Theme" in path:
            theme_dict[key] = entry
        elif "BTA_Starters_Base" in path:
            base_dict[key] = entry
        else:
            other[key] = entry
    
    # python nonsense to sort alphabetically
    base_dict = dict(sorted(base_dict.items(), key=lambda kv: kv[0].lower()))
    theme_dict = dict(sorted(theme_dict.items(), key=lambda kv: kv[0].lower()))

    context = {
        "base_dict": base_dict,
        "theme_dict": theme_dict,
    }

    if "GITHUB_ACTIONS" in os.environ or "LOCAL_OVERRIDE" in os.environ:
        # Wiki page writing
        print("Posting to the wiki")
        page_title = "Faction Starter Lists"
        genUtilities.post_to_wiki(session, csrf_token, page_title, template.render(**context))
    else:
        bulk_filename = "Faction_Starter_List.wiki"
        #pp(context)
        print("Writing locally: " + bulk_filename)
        with open(bulk_filename, mode="w", encoding="utf-8") as actuators:
                actuators.write(template.render(**context))
    
if __name__ == "__main__":
    #results = starterListParser.process_files("../DynamicShops/fshops", "itemList_")
    results = starterListParser.process_list_files(starter_list)
    #pp(results)
    render_starterList(results)
from jinja2 import Environment, FileSystemLoader
import os
import json
import requests
import starterCollectionParser
import genUtilities
from pprint import pp
from settings import *

template = environment.get_template("factionItemCollection.tpl")
if os.getenv("WIKI_USER") and os.getenv("WIKI_PASS"):
    session, csrf_token = genUtilities.create_wiki_session()()

def render_starterCollection(collection, name, entries):
    context = {
        "collection_name": name,
        "entries": entries
    }
    name = name.replace(' ', '_')

    if "GITHUB_ACTIONS" in os.environ or "LOCAL_OVERRIDE" in os.environ:
        # Wiki page writing
        print("Posting to the wiki")
        page_title = "Template:" + collection
        genUtilities.post_to_wiki(session, csrf_token, page_title, template.render(**context))
    else:
        bulk_filename = "Template:" + collection + ".wiki"
        #pp(context)
        print("Writing locally: " + bulk_filename)
        with open(bulk_filename, mode="w", encoding="utf-8") as collections:
                collections.write(template.render(**context))

if __name__ == "__main__":
    #results = starterCollectionParser.process_files("../DynamicShops/fshops", "itemCollection_")
    results = starterCollectionParser.process_collection_files(starter_collection_list)
    #pp(results)
    
    for starterCollection,items in results.items():
        #pp(items)
        for name,entries in items.items():
            #pp(entries)
            render_starterCollection(starterCollection, name, entries)
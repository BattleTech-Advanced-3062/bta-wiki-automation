from jinja2 import Environment, FileSystemLoader
import os
import json
import requests
import dropshipParser
import genUtilities
from pprint import pp
from settings import *

template = environment.get_template("dropship_entry.tpl")
#session, csrf_token = genUtilities.create_wiki_session()

def render_dropship(dropship):
    dropship_name = dropship.get("name")
    context = dropship
    if "GITHUB_ACTIONS" in os.environ or "LOCAL_OVERRIDE" in os.environ:
        # Wiki page writing
        print("Posting to the wiki:" + dropship_name + "_Dropship")
        page_title = dropship_name + "_Dropship"
        genUtilities.post_to_wiki(session, csrf_token, page_title, template.render(**context))
    else:
        bulk_filename = dropship_name + "_Dropship.wiki"
        #pp(context)
        print("Writing locally: " + bulk_filename)
        with open(bulk_filename, mode="w", encoding="utf-8") as collections:
                collections.write(template.render(**context))

if __name__ == "__main__":
    #results = dropshipParser.process_files("../DynamicShops/fshops", "itemCollection_")
    results = dropshipParser.process_dropship_files(dropship_dir_list)
    #pp(results)
    
    for dropship in results.values():
        #pp(dropship)
        render_dropship(dropship)
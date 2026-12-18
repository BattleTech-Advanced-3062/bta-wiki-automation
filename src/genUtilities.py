import os
import requests
import json
from settings import *
import re
from pprint import pp
from collections import Counter
from pathlib import Path



def create_wiki_session():

    username = os.getenv("WIKI_USER")
    password = os.getenv("WIKI_PASS")

    if not username or not password:
        raise ValueError("Username or password not found in environment variables.")

    session = requests.Session()

    # Step 1: Get a login token
    login_token_resp = session.get(api_url, params={
        "action": "query",
        "meta": "tokens",
        "type": "login",
        "format": "json"
    })
    login_token_data = parse_json_response(login_token_resp, "Fetching login token")

    try:
        login_token = login_token_data["query"]["tokens"]["logintoken"]
    except KeyError:
        raise RuntimeError(f"Unexpected login token response: {login_token_data}") from None

    # Step 2: Log in
    login_resp = session.post(api_url, data={
        "action": "login",
        "lgname": username,
        "lgpassword": password,
        "lgtoken": login_token,
        "format": "json"
    })
    login_data = parse_json_response(login_resp, "Logging in")

    if login_data.get("login", {}).get("result") != "Success":
        raise Exception("Login failed: " + str(login_data))

    # Step 3: Fetch the CSRF token
    csrf_token_resp = session.get(api_url, params={
        "action": "query",
        "meta": "tokens",
        "format": "json"
    })
    csrf_data = parse_json_response(csrf_token_resp, "Fetching CSRF token")

    try:
        csrf_token = csrf_data["query"]["tokens"]["csrftoken"]
    except KeyError:
        raise RuntimeError(f"Unexpected CSRF token response: {csrf_data}") from None

    return session, csrf_token

def parse_json_response(resp: requests.Response, step: str) -> dict:
    """Return resp.json(), or raise an error that includes what the server actually sent."""
    try:
        return resp.json()
    except requests.exceptions.JSONDecodeError:
        body = resp.text.strip()
        preview = body[:500] + ("..." if len(body) > 500 else "")
        raise RuntimeError(
            f"{step}: expected JSON but got something else.\n"
            f"  URL: {resp.url}\n"
            f"  Status: {resp.status_code}\n"
            f"  Content-Type: {resp.headers.get('Content-Type')}\n"
            f"  Body: {preview or '<empty>'}"
        ) from None

def fetch_csrf_token(session):
    csrf_token_resp = session.get(api_url, params={
        "action": "query",
        "meta": "tokens",
        "format": "json"
    })
    return csrf_token_resp.json()["query"]["tokens"]["csrftoken"]

def post_to_wiki(session, csrf_token, page_title, page_content):
    # Step 4: Make the POST request to edit the page
    edit_resp = session.post(api_url, data={
        "action": "edit",
        "title": page_title,
        "text": page_content,
        "token": csrf_token,
        "format": "json"
    })

    # Check if the edit was successful
    if edit_resp.json().get("edit", {}).get("result") == "Success":
        return True
    elif edit_resp.json().get("error", {}).get("code") == "badtoken":
        print("Invalid CSRF token. Refreshing and retrying once...")

        csrf_token = fetch_csrf_token(session)
        edit_resp = session.post(api_url, data={
            "action": "edit",
            "title": page_title,
            "text": page_content,
            "token": csrf_token,
            "format": "json"
        })

        if edit_resp.json().get("edit", {}).get("result") == "Success":
            return True
        else:
            print(f"Failed to edit page '{page_title}':", edit_resp.json())
            return False
    else:
        print(f"Failed to edit page '{page_title}':", edit_resp.json())
        return False

    
def index_csv_files(directories):
    csv_files = {}
    # Walk through directories recursively
    for directory in directories:
        for root, _, files in os.walk(directory):
            for file in files:
                # Check if the file ends with .csv
                if file.endswith('.csv'):
                    file_name = file[:-4]
                    full_path = os.path.join(root, file)
                    # Add the file path to the list for this file name
                    if file_name in csv_files:
                        csv_files[file_name].append(full_path)
                    else:
                        csv_files[file_name] = [full_path]
    return csv_files


def get_display_name(item):
    for root, dirs, files in os.walk(bta_dir):
        for file in files:
            # Check if the file is the target JSON file
            if file == item+".json":
                file_path = os.path.join(root, file)
                #pp(file_path)
                with open(file_path, 'r') as json_file:
                    data = json.load(json_file)
                    # Use UIName if available, otherwise use Name because fucking vehicledefs
                    ui_name = data['Description'].get('UIName', data['Description'].get('Name'))
                    return ui_name

def transform_settings_to_details(path: str, top_level, id) -> dict:
    with open(path, "r") as f:
        data = json.load(f)

    descriptions = []
    for setting in data.get(top_level, []):
        bonus = setting[id]
        # Copy the rest of the keys except "Bonus"
        entry = {k: v for k, v in setting.items() if k != id}
        descriptions.append({bonus: entry})

    #print("Details", descriptions)

    return {"Details": descriptions}

def map_details(descriptions, bonus_list, id):
    lookup = {}
    for item in descriptions.get("Details", []):
        for key, value in item.items():
            lookup[key] = value

    result = []

    #print(bonus_list)
    for entry in bonus_list:
        key, *rest = entry.split(":", 1)
        key = key.strip()

        # Values after colon, split on commas
        values = []
        if rest:
            values = [v.strip() for v in rest[0].split(",") if v.strip()]

        desc = lookup.get(key)
        if not desc:
            result.append(entry)   # fallback — no matching description
            continue

        # Plug values into the Full template
        try:
            text = desc[id].format(*values)
        except Exception:
            text = desc[id]   # fallback if formatting fails

        result.append(text)

    return "</br>".join(result)

def map_categories(details: dict, category_list: list | None, id: str):
    if not category_list:
        return "AMID SAYS GIVE THESE A CATEGORY"

    WEAPON_ID_PATTERN = re.compile(r"^.(/.+){3,}$")

    # Normalize category_list to always be a flat list of dicts
    if isinstance(category_list, dict):
        category_entries = [category_list]
    elif isinstance(category_list, list):
        category_entries = []
        for entry in category_list:
            if isinstance(entry, dict):
                category_entries.append(entry)
            elif isinstance(entry, list):
                # flatten nested lists
                for e in entry:
                    if isinstance(e, dict):
                        category_entries.append(e)
    else:
        # unknown type
        return "AMID SAYS GIVE THESE A CATEGORY"

    # Build lookup: "w/x/y/z" -> detail dict
    lookup = {}
    for item in details.get("Details", []):
        if isinstance(item, dict):
            for key, value in item.items():
                lookup[key] = value

    # Find first CategoryID that matches weapon pattern and return the requested field
    for entry in category_entries:
        cid = entry.get("CategoryID")
        if cid and WEAPON_ID_PATTERN.match(cid):
            detail = lookup.get(cid)
            if detail and id in detail:
                return detail[id]

    # ✅ Explicit fallback
    return "AMID SAYS GIVE THESE A CATEGORY"

def format_crit_chance(multiplier: float) -> int:
    return 0 if multiplier == 1 else int((multiplier - 1) * 100)

def clean_vehicle_pathing(value):
    return value.rsplit("_", 1)[-1].capitalize() if value else ""

def extract_weapon_category(data: dict) -> str | None:
    category = data.get("Custom", {}).get("Category")

    if isinstance(category, dict):
        cat_ids = [category.get("CategoryID", "")]
    elif isinstance(category, list):
        cat_ids = [
            entry.get("CategoryID", "")
            for entry in category
            if isinstance(entry, dict)
        ]
    else:
        return None

    for cat_id in cat_ids:
        if cat_id.startswith("w/"):
            return cat_id.split("/")[-1]
        elif cat_id is None:
            cat_id = "uncategorized"
            return cat_id

    return None

def normalize_modes(modes):
    if not modes:
        return None

    def transform(mode):
        out = {}
        for k, v in mode.items():
            if k == "UIName":
                continue
            if k == "CriticalChanceMultiplier":
                out[k] = format_crit_chance(v)
            else:
                out[k] = v
        return out

    return {
        mode.get("UIName"): transform(mode)
        for mode in modes
        if isinstance(mode, dict) and mode.get("UIName")
    }

def strip_color_tags(text):
    text = re.sub(r'<color=[^>]+>', '', text)
    text = re.sub(r'</color>', '', text)
    return text

def get_explosion_damage(data):
    explosion = data.get("Custom", {}).get("ComponentExplosion", {})

    if not explosion:
        return "None"

    parts = []

    if "ExplosionDamage" in explosion:
        parts.append(f"Damage: {explosion['ExplosionDamage']}")

    if "HeatDamage" in explosion:
        parts.append(f"Heat: {explosion['HeatDamage']}")

    if "StabilityDamage" in explosion:
        parts.append(f"Stability: {explosion['StabilityDamage']}")

    return "</br>".join(parts)

def is_stackable(filepath, name):
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    for setting in data.get("Settings", []):
        if setting.get("Name") == name:
            for limit in setting.get("BaseLimits", []):
                if limit.get("Max") == 1:
                    return False
            return True

    return True

def extract_bonus_value(effects_list, bonus):
    for entry in effects_list:
        if entry.startswith(bonus + ":"):
            return entry.split(":", 1)[1].strip()

    return None

def get_linked_location_counts(data):
    links = data.get("Custom", {}).get("Linked", {}).get("Links", [])

    locations = Counter(
        link.get("Location")
        for link in links
        if link.get("Location")
    )

    return "</br>".join(
        f"{location}: {count}"
        for location, count in locations.items()
    )

def faction_table_lookup(faction, field):
    return faction_lookup.get(faction, {}).get(field)

def load_history_file(path: str, history_id: str) -> dict:

    filename = f"{history_id}.json"

    for directory in dropshipupgrade_dir_list:
        for match in sorted(Path(directory).rglob(filename)):
            with open(match, encoding="utf-8") as f:
                return json.load(f)


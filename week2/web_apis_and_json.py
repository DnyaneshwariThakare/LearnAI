"""
=============================================================================
 WEB APIs AND JSON - SIMPLE EXAMPLES
=============================================================================
Setup (once):   pip install requests
Run:            python web_apis_and_json.py

Part A  JSON       -> a text format for data (works offline)
Part B  Web APIs   -> asking another computer for data over HTTP
Part C  Putting it together + good practices

The practice API used is https://jsonplaceholder.typicode.com
(a free fake API made for learning; nothing you send is really saved).
"""

import json

import requests


def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# #############################################################################
# PART A - JSON
# #############################################################################
# JSON (JavaScript Object Notation) is plain text that looks almost like
# Python dicts and lists. Almost every web API sends and receives it.
#
#   JSON            Python
#   --------------  ----------
#   object { }      dict
#   array [ ]       list
#   string "x"      str
#   number 1, 2.5   int, float
#   true / false    True / False
#   null            None

section("A1. JSON text -> Python  (json.loads)")
# loads = "load from String". The text must use DOUBLE quotes.
text = '{"name": "Asha", "age": 21, "skills": ["Python", "SQL"], "married": false, "boss": null}'
person = json.loads(text)
print(type(person))               # <class 'dict'>
print(person["name"])             # Asha
print(person["skills"][0])        # Python
print(person["married"], person["boss"])   # False None

section("A2. Python -> JSON text  (json.dumps)")
# dumps = "dump to String".
data = {"name": "Ravi", "age": 22, "scores": [90, 85], "active": True, "nick": None}
as_text = json.dumps(data)
print(as_text)                    # {"name": "Ravi", ..., "active": true, "nick": null}
print(type(as_text))              # <class 'str'>

print(json.dumps(data, indent=2))             # pretty-print with 2-space indent
print(json.dumps(data, sort_keys=True))       # keys in alphabetical order
print(json.dumps({"city": "Pune", "note": "café"}, ensure_ascii=False))  # keep non-ASCII

section("A3. Reading and writing JSON FILES  (json.load / json.dump)")
# No "s" at the end = works with a FILE instead of a string.
with open("sample.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)             # write Python object to a file

with open("sample.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)                    # read it back
print(loaded == data)                        # True -> round trip works

section("A4. Nested JSON")
order = json.loads("""
{
  "order_id": 101,
  "customer": {"name": "Meena", "city": "Pune"},
  "items": [
    {"product": "Pen",  "qty": 3, "price": 10},
    {"product": "Book", "qty": 1, "price": 250}
  ]
}
""")
print(order["customer"]["city"])             # Pune     (dict inside dict)
print(order["items"][1]["product"])          # Book     (dict inside list)
total = sum(i["qty"] * i["price"] for i in order["items"])
print("Total:", total)                       # 280

section("A5. Invalid JSON and missing keys")
try:
    json.loads("{'name': 'Asha'}")           # single quotes are NOT valid JSON
except json.JSONDecodeError as e:
    print("Bad JSON:", e)

print(order.get("coupon", "no coupon"))      # .get() avoids KeyError

section("A6. Things JSON cannot store directly")
from datetime import datetime
try:
    json.dumps({"when": datetime.now()})     # dates are not JSON types
except TypeError as e:
    print("Error:", e)
# Fix: convert to a string yourself (or use default=str)
print(json.dumps({"when": datetime(2026, 1, 15, 9, 30)}, default=str))


# #############################################################################
# PART B - WEB APIs
# #############################################################################
# An API (Application Programming Interface) lets programs talk to each
# other. A WEB API is used over HTTP: you send a REQUEST to a URL and get a
# RESPONSE back, usually containing JSON.
#
# Request parts:   method + URL (+ headers) (+ body)
# Common methods:
#   GET     read data                POST    create new data
#   PUT     replace data             PATCH   change part of data
#   DELETE  remove data
#
# Common status codes in the response:
#   200 OK            201 Created         204 No Content
#   400 Bad Request   401 Unauthorized    403 Forbidden
#   404 Not Found     429 Too Many Requests
#   500 Server Error

BASE = "https://jsonplaceholder.typicode.com"


def run_api_examples():
    section("B1. GET - read one item")
    response = requests.get(f"{BASE}/todos/1", timeout=10)   # ALWAYS set a timeout
    print("status code :", response.status_code)             # 200
    print("ok?         :", response.ok)                       # True for codes < 400
    print("content-type:", response.headers["Content-Type"])  # application/json...
    print("raw text    :", response.text)                     # the JSON as a string
    todo = response.json()                                   # JSON -> Python dict
    print("title       :", todo["title"])

    section("B2. GET - a list of items")
    posts = requests.get(f"{BASE}/posts", timeout=10).json()  # list of dicts
    print("number of posts:", len(posts))                     # 100
    print("first title    :", posts[0]["title"])
    for post in posts[:3]:                                    # first three only
        print(f"  #{post['id']}: {post['title'][:40]}")

    section("B3. Query parameters  (?key=value)")
    # Filters are sent in the URL after "?". Let requests build it with params=.
    resp = requests.get(f"{BASE}/comments", params={"postId": 1}, timeout=10)
    print("URL used:", resp.url)       # .../comments?postId=1
    print("comments for post 1:", len(resp.json()))

    section("B4. POST - create something")
    new_post = {"title": "Learning APIs", "body": "It is fun", "userId": 1}
    resp = requests.post(f"{BASE}/posts", json=new_post, timeout=10)
    # json=  -> converts the dict to JSON AND sets the Content-Type header
    print("status:", resp.status_code)       # 201 Created
    print("server replied:", resp.json())    # includes the new id (fake: 101)

    section("B5. PUT / PATCH / DELETE")
    resp = requests.put(f"{BASE}/posts/1",
                        json={"id": 1, "title": "New", "body": "New body", "userId": 1},
                        timeout=10)                       # replace the whole item
    print("PUT   :", resp.status_code, resp.json()["title"])

    resp = requests.patch(f"{BASE}/posts/1", json={"title": "Only title"}, timeout=10)
    print("PATCH :", resp.status_code, resp.json()["title"])   # change one field

    resp = requests.delete(f"{BASE}/posts/1", timeout=10)
    print("DELETE:", resp.status_code)               # 200

    section("B6. Headers  (extra information sent with a request)")
    headers = {
        "Accept": "application/json",                # I want JSON back
        "User-Agent": "my-learning-script/1.0",      # who is calling
        # "Authorization": "Bearer <token>",         # how secret keys are sent
    }
    resp = requests.get(f"{BASE}/users/1", headers=headers, timeout=10)
    user = resp.json()
    print(user["name"], "-", user["email"])
    print("address city:", user["address"]["city"])  # nested JSON

    section("B7. Errors: 404 and raise_for_status()")
    resp = requests.get(f"{BASE}/todos/99999", timeout=10)
    print("status:", resp.status_code)               # 404 - does NOT raise by itself
    try:
        resp.raise_for_status()                      # turns 4xx/5xx into an exception
    except requests.HTTPError as e:
        print("HTTP error:", e)

    section("B8. Handling network problems")
    try:
        requests.get("https://this-site-does-not-exist-12345.com", timeout=5)
    except requests.ConnectionError:
        print("Could not connect (no internet or wrong address)")
    try:
        requests.get("https://httpbin.org/delay/5", timeout=0.5)   # server too slow
    except requests.Timeout:
        print("Request timed out")
    except requests.RequestException as e:         # parent of all requests errors
        print("Request failed:", type(e).__name__)


# #############################################################################
# PART C - PUTTING IT TOGETHER
# #############################################################################
def get_json(url, **params):
    """Reusable helper: GET a URL and return the decoded JSON, or None on error."""
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()       # fail on 4xx / 5xx
        return response.json()            # fail if the body is not JSON
    except requests.RequestException as e:
        print("Request problem:", e)
    except ValueError:                    # JSON decoding error
        print("Server did not send valid JSON")
    return None


def run_mini_project():
    section("C1. Mini project: users and how many todos each has completed")
    users = get_json(f"{BASE}/users")
    if users is None:
        return

    report = {}
    for user in users[:3]:                                   # keep it quick
        todos = get_json(f"{BASE}/todos", userId=user["id"])  # ?userId=...
        done = sum(1 for t in todos if t["completed"])        # count True values
        report[user["name"]] = {"done": done, "total": len(todos)}

    print(json.dumps(report, indent=2))

    # Save the result to a JSON file for later use
    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print("Saved report.json")


if __name__ == "__main__":
    try:
        run_api_examples()
        run_mini_project()
    except requests.RequestException as e:
        print("\nPart B/C needs internet access:", e)

    print("""
SUMMARY
 * JSON: json.loads / json.dumps (strings), json.load / json.dump (files).
 * API:  requests.get / post / put / patch / delete  -> a Response object.
 * response.status_code, response.ok, response.text, response.json()
 * Pass query strings with params=..., send JSON with json=..., add headers=...
 * ALWAYS use timeout=..., check the status, and handle exceptions.
 * Never hard-code secrets (API keys) in files; use environment variables.
""")

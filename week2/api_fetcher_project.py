from datetime import datetime
import json
import os
import requests

FILE_NAME = "api_history.json"

class GitHubFetcher:
    """Class to manage API requests and data parsing."""
    
    def __init__(self, username):
        self.username = username
        self.url = f"https://api.github.com/users/{username}"

    def fetch_data(self):
        """Fetches profile info and attaches a local timestamp."""
        try:
            response = requests.get(self.url, timeout=5)
            if response.status_code == 200:
                raw_data = response.json()
                
                # Extract selected fields and add timestamp
                return {
                    "username": raw_data.get("login"),
                    "name": raw_data.get("name", "N/A"),
                    "public_repos": raw_data.get("public_repos", 0),
                    "followers": raw_data.get("followers", 0),
                    "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
            else:
                print(f"API Error: Server returned status code {response.status_code}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Network error encountered: {e}")
            return None


def load_history():
    """Reads existing JSON history file or returns an empty list."""
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_history(history):
    """Writes updated history list back to the JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def main():
    target_users = ["octocat", "torvalds"]
    history = load_history()

    print("--- Starting API Data Extraction ---")
    for user in target_users:
        fetcher = GitHubFetcher(user)
        record = fetcher.fetch_data()
        
        if record:
            history.append(record)
            print(f"Fetched record for '{user}'")

    # Save updated list to disk
    save_history(history)
    print(f"\nSaved snapshot to '{FILE_NAME}'. Total entries recorded: {len(history)}")

    # Sort history entries by 'public_repos' using lambda and list comprehension
    sorted_history = sorted(history, key=lambda r: r["public_repos"], reverse=True)
    high_repo_users = [r["username"] for r in sorted_history if r["public_repos"] > 5]
    print(f"Users with > 5 public repos: {high_repo_users}")


if __name__ == "__main__":
    main()
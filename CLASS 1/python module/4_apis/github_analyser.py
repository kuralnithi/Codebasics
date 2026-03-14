import requests


def analyze_github_user(username: str) -> None:
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print(f"Name: {data['name']}")
        print(f"Public Repos: {data['public_repos']}")
        print(f"Followers: {data['followers']}")
        print(f"Following: {data['following']}")
    else:
        print(f"Failed to retrieve data for {username}")


if __name__ == "__main__":
    analyze_github_user("kuralnithi")
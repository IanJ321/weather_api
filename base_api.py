import requests

class BaseAPI:
    def __init__(self, base_url, api_key):
        self.base_url = base_url
        self.api_key = api_key

    def get_api(self, endpoint, params):
        try:
            response = requests.get(f"{self.base_url}{endpoint}", params=params, timeout=10)
            response.raise_for_status()
        except requests.exceptions.Timeout:
            print("Error: Request timed out, please try again.")
        except requests.exceptions.ConnectionError:
            print("Error: Network connection issue.")
        except requests.exceptions.HTTPError as e:
            print(f"HTTP Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
        return None
  
import requests

class CityClass:
    """Класс для получения города по IP"""
    
    def get_city(self, ip):
        response = requests.get(f"https://ipinfo.io/{ip}/geo")
        return response.json().get("city", "не найден")
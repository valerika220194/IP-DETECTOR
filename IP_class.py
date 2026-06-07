import requests

class IPClass:
    """Класс для получения IP-адреса"""
    
    def get_ip(self):
        response = requests.get("https://api.ipify.org?format=json")
        return response.json()["ip"]
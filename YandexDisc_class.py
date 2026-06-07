import requests
import os

class YandexDisc_class:
    """Класс для работы с Яндекс.Диском"""
    
    def __init__(self, token):
        self.token = token
        self.headers = {"Authorization": f"OAuth {token}"}
    
    def upload_file(self, file_path, folder_name="IpDetector"):
        
        create_url = "https://cloud-api.yandex.net/v1/disk/resources"
        requests.put(create_url, headers=self.headers, params={"path": folder_name})
        
        
        upload_url = "https://cloud-api.yandex.net/v1/disk/resources/upload"
        params = {"path": f"{folder_name}/{file_path}", "overwrite": "true"}
        response = requests.get(upload_url, headers=self.headers, params=params)
        href = response.json()["href"]
        
        
        with open(file_path, "rb") as f:
            requests.put(href, data=f)
        
        os.remove(file_path)
        
import json
from IP_class import IPClass
from City_class import CityClass
from YandexDisc_class import YandexDisc_class

def main():
    
    ip_class = IPClass()
    ip = ip_class.get_ip()
    print("Твой IP:", ip)
    

    city_class = CityClass()
    city = city_class.get_city(ip)
    print("Твой город:", city)
    
    
    data = {"ip": ip, "city": city}
    filename = "result_data.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    
    
    token = input("Введи токен Яндекс.Диска: ")
    yadisk = YandexDisc_class(token)
    yadisk.upload_file(filename)
    
    print("Готово!")

if __name__ == "__main__":
    main()
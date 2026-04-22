import requests
import sys

def loop():
    for word in sys.stdin:
        word = word.strip()

        res = requests.get(f"https://jsonplaceholder.typicode.com/{word}")

        if res.status_code != 404:
            try:
                data = res.json()
                print(data)
            except:
                print(res.text)

loop()
        
        

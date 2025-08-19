import requests
from bs4 import BeautifulSoup
url="https://www.w3schools.com/python/"
try:
    res=requests.get(url)
    res.raise_for_status()
    soup=BeautifulSoup(res.text,"html.parser")
    headlines=soup.find_all("h1")
    print("Top headline")
    for i,headline in enumerate(headlines,1):
        title=headline.get_text(" ",strip=True)
        print(f"{i}. {title}")
except requests.RequestException as e:
    print("Error",e)
except Exception as e:
    print("Unexpected error",e)
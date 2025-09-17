import requests
from bs4 import BeautifulSoup
import schedule
import time

def test():
    url = "https://jumia.com.ng/" 

    # Fetch the HTML content
    response = requests.get(url)
    content = response.content
    #print(content)
    # Parse the HTML using Beautiful Soup
    soup = BeautifulSoup(content, "html.parser")
    
    findall_tag = soup.find_all("div.prc")
    for link in findall_tag:
        print(link.get("id"))  
    #print(title_tag.string)
    #print(paragraph_tag.string)
    print(findall_tag)

schedule.every(30).minutes.do(test)
test()
while True:
    schedule.run_pending()
    time.sleep(1)
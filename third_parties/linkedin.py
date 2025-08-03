
import os
import requests
from dotenv import load_dotenv

load_dotenv()


def scrape_linkein_profile(linkein_profile_url: str, mock: bool = False):
 

#    :param linkein_profile_url:
#    :param mock:
#    :return:

#    global response

#    :param linkein_profile_url: 
#    :param mock: 
#    :return:

    if mock:
        #linkein_profile_url="https://gist.githubusercontent.com/emarco177/859ec7d786b45d8e3e3f688c6c9139d8/raw/5eaf8e46dc29a98612c8fe0c774123a7a2ac4575/eden-marco-scrapin.json"
        linkein_profile_url="https://gist.github.com/rafa-acosta/c8f43df14564d6bba84b50b4a9c85067"
        resp = requests.get(linkein_profile_url, timeout=10)
    else:
        api_endpoint = "https://app.scrapin.io/api/enrichment/profile"
        params = {
            "apikey": os.environ["SCRAPIN_API_KEY"],
            "linkedInUrl": linkein_profile_url,
        }
        response = requests.get(
            api_endpoint,
            params=params,
            timeout=10,
        )

    data = response.json().get("person")

if __name__ == "__main__":
    print(
        scrape_linkein_profile(
            linkein_profile_url="https://www.linkedin.com/in/rafacosta/",
        )
    )


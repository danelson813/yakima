# yakima/src/helpers/utils.py

# import pandas as pd
import requests
from bs4 import BeautifulSoup as bs
from fake_useragent import UserAgent
import os

url = os.getenv("URL")


def get_soup(url):
    ua = UserAgent()
    headers = {"user-agent": ua.random}
    page = requests.get(url, headers=headers)
    soup = bs(page.content, "html.parser")
    return soup

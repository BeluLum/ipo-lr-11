import requests
from bs4 import BeautifulSoup, Tag
import json

r = requests.get('https://github.com/trending')


soup = BeautifulSoup(r.text, "html.parser")

main_container = soup.find("div", attrs={"data-hpc": True})

repos = []

for box_row in main_container.children:

    if isinstance(box_row, Tag):
        h2 = box_row.find("h2", recursive=False)
        a = h2.find("a", recursive=False)
        repo_name = a.attrs["href"][1:]

        stars_div = box_row.find("div", recursive=False, class_="color-fg-muted")
        stars_span = stars_div.find("span", class_="float-sm-right")
        stars_str = list(stars_span.children)[2]

        repos.append({"name": repo_name, "stars_count": stars_str.split()[0]})

for single_info in repos:
    print(f'Название репозитория: {single_info["name"]}; Колличество звезд: {single_info["stars_count"]}')

with open('data.json', 'w') as file:
    file.write(json.dumps(repos))


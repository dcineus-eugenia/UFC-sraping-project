import requests
from bs4 import BeautifulSoup

all_links = []
for link in range(1, 2):
    link = f"https://www.ufc.com/athletes/all?gender=1&search=&page={link}"
    all_links.append(link)

all_athlete = []
for link in all_links:
    print(link)
    response = requests.get(link)
    html_code = response.text
    soup = BeautifulSoup(html_code, "html.parser")

    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith("/athlete/"):
            full_url = "https://www.ufc.com" + href
            all_athlete.append(full_url)
            print(all_athlete)

all_athlete = list(set(all_athlete))
print(f"Found {len(all_athlete)} fighter profiles.")


fighters_data = []

for url in all_athlete:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    name = soup.find("h1").text.strip() if soup.find("h1") else None
    nickname_tag = soup.find("p", class_="hero-profile__nickname")
    nickname = nickname_tag.text.strip() if nickname_tag else None

    stats_dict = {}
    stats_fields = soup.find_all("div", class_="c-bio__field")
    for field in stats_fields:
        label_tag = field.find("div", class_="c-bio__label")
        value_tag = field.find("div", class_="c-bio__text")
        if label_tag and value_tag:
            label = label_tag.text.strip()
            value = value_tag.text.strip()
            stats_dict[label] = value


    fighters_data.append({
        "name": name,
        "nickname": nickname,
        "height": stats_dict.get("Height"),
        "weight": stats_dict.get("Weight"),
        "reach": stats_dict.get("Reach"),
        "url": url
    })

print("Scraping complete!")

fighters_data = []
for url in all_athlete:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    name = soup.find("h1").text.strip() if soup.find("h1") else None
    nickname = soup.find("p", class_="hero-profile__nickname")
    nickname = nickname.text.strip() if nickname else None

    stats = soup.find_all("div", class_="c-bio__text")
    height_inch = stats[0].text.strip() if len(stats) > 0 else None
    weight = stats[1].text.strip() if len(stats) > 1 else None
    reach_arm = stats[2].text.strip() if len(stats) > 2 else None
    reach_leg = stats[3].text.strip() if len(stats) > 3 else None

    fighters_data.append({
        "name": name,
        "nickname": nickname,
        "height": height_inch,
        "weight": weight,
        "reach_arm": reach_arm,
        "reach_leg": reach_leg,
        "url": url
    })

print(fighters_data)

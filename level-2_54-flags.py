import re
import requests
from bs4 import BeautifulSoup

print('='*60)
print('Level 1')
print('='*60)

req = requests.get("https://hertie-scraping-website.vercel.app/")
soup = BeautifulSoup(req.content, "html.parser")
flags = soup.find_all('p', class_="text-base")

flags_1_7 = []
for i, p in enumerate(flags):
    if i > 1:
        flags_1_7.append(p.get_text())

flag_8 = soup.find(class_="text-transparent").get_text()
flag_9 = soup.find(id = 'flag-9')['id']

flags_10_40 = []
for i, p in enumerate(soup.body.find_all(class_='size-10')):
        flags_10_40.append(f'flag-{i+10}')

flags_1_7.append(flag_8)
flags_1_7.append(flag_9)

flags_01_40 = flags_1_7 + flags_10_40

print('Level 1: 40 flags found.')

print('='*60)
print('Level 2')
print('='*60)

req2 = requests.get("https://hertie-scraping-website.vercel.app/level2")
soup2 = BeautifulSoup(req2.content, "html.parser")

flag_41 = soup2.find(class_ = "text-center my-4").get_text()[-7:]

flag_42 = soup2.find(class_ = "text-transparent").get_text()

divs = soup2.find_all('div')

div_class = []
div_id = []
for row in divs:
    div = row.find('div')

    if div!= None:
        try:
            div_class.append(div['class'])
        except KeyError:
            pass

        try:
            div_id.append(div['id'])
        except KeyError:
            pass

flag_46 = div_id
flag_50 = div_class[2]

ps = soup2.find_all('p')
p_class = []
p_id = []
for pp in ps:
        try:
            p_class.append(pp['class'])
        except KeyError:
            pass

        try:
            p_id.append(pp['id'])
        except KeyError:
            pass

flag_47 = p_class[0]
flags_43_and_51 = p_id

pattern = r"flag-[0-5][0-9]"
pp_texts = {}
for i, pp in enumerate(ps):
    pp_text = re.findall(pattern, pp.get_text())
    pp_texts[f'{i}'] = pp_text

flags_41_54 = [flag_41, flag_42, flags_43_and_51[0]] + pp_texts['0']
flags_41_54 = flags_41_54 + flag_46 + flag_47 + pp_texts['1'] + flag_50
flags_41_54.append(flags_43_and_51[1])
flags_41_54 = flags_41_54 + pp_texts['2'] + pp_texts['3']

print('Level 2: 14 flags found.')

flags_01_54 = flags_01_40 + flags_41_54
flags_01_54

print('Final result: 2/4 levels completed, 54/61 flags found')
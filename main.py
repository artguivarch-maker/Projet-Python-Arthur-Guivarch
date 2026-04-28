from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import time
import csv

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option('prefs', {'profile.managed_default_content_settings.media_stream': 2})
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument('--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies')
options.add_argument('--autoplay-policy=user-required')

ua = UserAgent()
user_agent = ua.random
options.add_argument(f'user-agent={user_agent}')

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://boutique.canalplus.com/')
print('Page chargée')

monbouton = WebDriverWait(monpilote, timeout=10).until(
    expected_conditions.element_to_be_clickable((
        By.XPATH, '/html/body/div[1]/div/div/div/div/div/div[3]/button[2]'
    ))
)
time.sleep(0.5)
monbouton.click()
print('Cookie cliqué')

listNoms = WebDriverWait(monpilote, timeout=10).until(
    expected_conditions.presence_of_all_elements_located((
        By.XPATH, '/html/body/div[2]/div/div/main/div/div[3]/div/div[3]/div/div[2]/div[2]/div/div/ul/li[*]/div/div/div[1]/h3'
    ))
)

listPrix = WebDriverWait(monpilote, timeout=10).until(
    expected_conditions.presence_of_all_elements_located((
        By.XPATH, '/html/body/div[2]/div/div/main/div/div[3]/div/div[3]/div/div[2]/div[2]/div/div/ul/li[*]/div/div/div[2]/div[1]/div/div/span[1]/span[2]'
    ))
)

listEngagements = WebDriverWait(monpilote, timeout=10).until(
    expected_conditions.presence_of_all_elements_located((
        By.XPATH, '/html/body/div[2]/div/div/main/div/div[3]/div/div[3]/div/div[2]/div[2]/div/div/ul/li[*]/div/div/div[2]/div[1]/div/div/span[2]/span'
    ))
)

a = []
a.append(['Offre', 'Prix', 'Engagement'])

for i in range(len(listNoms)):
    nom = listNoms[i].text
    prix = listPrix[i].text
    engagement = listEngagements[i].text
    if nom != "":
        r = [nom, prix, engagement]
        a.append(r)
        print(nom, '-', prix, '-', engagement)

print(a)

fichier = open('canalplus.csv', 'w')
écrivain = csv.writer(fichier, delimiter=',')
écrivain.writerows(a)
fichier.close()
print('Fichier enregistré')

input('Presser une touche pour quitter...')
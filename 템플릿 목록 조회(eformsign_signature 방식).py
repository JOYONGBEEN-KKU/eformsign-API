import requests
from access_token import access_token
import json
import pprint

company_id = 'a9437181923f4a428f31eaa3c5c70065'
url = f'https://kr-api.eformsign.com/v2.0/api/companies/{company_id}/use_status'
token = access_token()
headers = {'accept': 'application/json'}
headers['Authorization'] = f'Bearer {token}'

# with open('./document_data.json', encoding = 'UTF-8' ) as data:
    # data = data.read().encode('UTF-8')
r = requests.get(url=url,headers=headers).json()
print(r)
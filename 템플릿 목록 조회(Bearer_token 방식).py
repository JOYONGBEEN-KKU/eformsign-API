import requests
from access_token_bearer import access_token_bearer
import json
import pprint

company_id = 'a9437181923f4a428f31eaa3c5c70065'
url = f'https://kr-api.eformsign.com/v2.0/api/companies/{company_id}/use_status'
token = access_token_bearer()
headers = {'accept': 'application/json'}
headers['Authorization'] = f'Bearer {token}'

r = requests.get(url=url,headers=headers).json()
print(r)
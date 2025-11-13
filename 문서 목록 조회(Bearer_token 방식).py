import requests
from access_token_bearer import access_token_bearer
import json
from pprint import pprint


# url = 'https://kr-api.eformsign.com/v2.0/api/list_document'
url = 'https://kr-api.eformsign.com/v2.0/api/list_document?include_fields=true'
token = access_token_bearer()
headers = {'accept': 'application/json', 'Content-Type':'application/json'}
headers['Authorization'] = f'Bearer {token}'

# with open('./json/document_list.json', encoding = 'UTF-8' ) as data:
#     data = data.read().encode('UTF-8')
data={
        "type": "04", # 01: 처리할 문서, 02: 진행중 문서, 03: 완료된 문서, 04: 문서 목록
        "title_and_content": "", # 제목 및 내용에 포함
        "title": "",  # 제목 포함
        "content": "", # 내용 포함
        "limit": "1000", # 최대 문서 조회 개수
        "skip": "0"  # limit을 1000으로 하고, skip을 20으로 하면 20 ~ 1000번째까지 문서 조회
      }
data= str(data).encode('UTF-8')
r = requests.post(url=url,data=data,headers=headers).json()
    
pprint(r) # 문서 목록 출력
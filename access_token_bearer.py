import requests # 데이터 요청 (설치 필요)
import os
import pandas as pd
import base64
import hashlib
import binascii
from time import time
from ecdsa import SigningKey, VerifyingKey, BadSignatureError
from ecdsa.util import sigencode_der, sigdecode_der


# API 정보
apikey = '4176ed13-0410-4658-863e-11d22ae13a06'  # API 키 값
secretkey = '1234'  # 비밀 키 값
adminid = 'encrabell@gmail.com'  # 대표 관리자 계정(고객님)

# Base64 인코딩
str_bytes = apikey.encode('utf-8')
str_base64 = base64.b64encode(str_bytes)
base64key = str_base64.decode('utf-8')


def access_token_bearer():
    global base64key, adminid, secretkey

    # execution_time을 현재 서버 시간으로 설정
    execution_time_int = int(time() * 1000)  # 밀리초 단위로 시간 생성
    execution_time = str(execution_time_int)

    # 요청 URL
    url = 'https://api.eformsign.com/v2.0/api_auth/access_token'
    # 요청 GOV URL
    # url = 'https://www.gov-eformsign.com/Service/v2.0/api_auth/access_token'

    # 요청 헤더 설정
    headers = {
        'accept': 'application/json',
        'eformsign_signature': f'Bearer {secretkey}',  # secretkey를 직접 사용
        'Authorization': f'Bearer {base64key}',
        'Content-Type': 'application/json',
    }

    # 요청 데이터 설정
    data = str({'execution_time': execution_time, 'member_id': adminid})

    # POST 요청
    response = requests.post(url=url, headers=headers, data=data)

    # 응답 처리
    if response.status_code == 200:
        json_response = response.json()
        access_token = json_response['oauth_token']['access_token']
        return access_token
    else:
        raise Exception(f"Error: {response.status_code}, Response: {response.text}")


# 함수 호출
try:
    token = access_token_bearer()
    print("Access Token:", token)
except Exception as e:
    print("An error occurred:", e)
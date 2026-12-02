import requests
from pathlib import Path

FILE_PATH = Path(__file__)
FILE_DIR = FILE_PATH.parent
IMAGES_DIR = FILE_DIR / 'images'
IMAGES_DIR.mkdir(exist_ok=True, parents=True)

BASE_URL = 'https://api.dicebear.com/11.x/pixel-art/'

def shekli_yukle(adamin_adi, sheklin_formati):
    url = f"{BASE_URL}{sheklin_formati}"

    try:
        response = requests.get(
            url,
            params={
                "seed" : adamin_adi,
                "rotate" : 0,
            }
        )
    except Exception as e:
        print('argumentlər düz deyil')
        print(e)
    return response

def create_save_path(adamin_adi, sheklin_formati):
	save_path = IMAGES_DIR / f'{adamin_adi}.{sheklin_formati}'
	return save_path

def shekli_save_et(response, save_path):
	with save_path.open('wb') as f:
		f.write(response.content)

kecerli_formatlar = ['jpg', 'jpeg', 'png', 'svg']

#--------------------------web----------------------

import streamlit as st

adamin_adi = st.text_input('adamın adı')
sheklin_formati = st.text_input('şəklin formatı')

if st.button('press button'):
    save_path = create_save_path(adamin_adi, sheklin_formati)
    response = shekli_yukle(adamin_adi, sheklin_formati)
    shekli_save_et(response, save_path)
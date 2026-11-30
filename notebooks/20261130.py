import requests
from pathlib import Path
import sys

CURRENT_DIR = Path(__file__).parent
IMAGES_DIR = CURRENT_DIR / 'images'
IMAGES_DIR.mkdir(exist_ok=True, parents=True)

BASE_URL = 'https://api.dicebear.com/11.x/pixel-art/'


def path_yarat(adamin_adi, sheklin_formati):
    file_path = IMAGES_DIR / f'{adamin_adi}.{sheklin_formati}'
    return file_path

def shekli_yukle(adamin_adi : str, sheklin_formati, *args, **kwargs):
    url = f'{BASE_URL}{sheklin_formati}'
    params = {
		"seed" : 'Ali',
	}
    for k,v in kwargs.items():
        params[k] = v

    try:
        response = requests.get(
            url,
            params=params
        )
    except Exception as e:
        print('argumentlər düz deyil')
        print(e)
    return response


def shekli_save_et(response, file_path):
    with file_path.open(mode='wb') as f:
        f.write(response.content)


file_name, adamin_adi, sheklin_formati, *qalan_sheyler = sys.argv

response = shekli_yukle(adamin_adi, sheklin_formati, size=256, rotate=0, eyesVariant='variant09', salam='sagol')
file_path = path_yarat(adamin_adi, sheklin_formati)

shekli_save_et(response, file_path)

# python .\20261130.py john png shaxta baba
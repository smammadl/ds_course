import streamlit as st
from src.logic import (
    create_save_path, 
    shekli_save_et,
    shekli_yukle
    )

with st.form("shekil_formu", clear_on_submit=True):
    adamin_adi = st.text_input('ad daxil et')
    sheklin_formati = st.selectbox(
        'formati sec', 
        ['png', 'jpeg', 'svg']
        )
    if st.form_submit_button('shekli yukle'):
        save_path = create_save_path(adamin_adi, sheklin_formati)
        response = shekli_yukle(adamin_adi, sheklin_formati)
        shekli_save_et(response, save_path)

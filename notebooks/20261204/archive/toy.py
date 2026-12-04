import streamlit as st

if 'count' not in st.session_state:
    st.session_state.count = 0

if st.button('click'):
    st.session_state.count += 1

st.write(st.session_state.count)

def reset_count():
    st.session_state.count = 0

st.button('reset', on_click=reset_count)
# streamlit
# pip install streamlit

import streamlit as st
import pandas as pd
import numpy as np


st.title('Hello, Python!')
st.write('Mano žiauriai kietas puslapis')
st.write('## Tai pirmas puslapis')

food = st.text_input('Megstamas patiekalas', 'Salotos')
if st.button('Patikrinti'):
    st.write(food)


data = pd.read_csv('movies.csv')
st.write(data)


dt = pd.DataFrame(np.random.randn(20, 4), columns=['v1', 'v2', 'v3', 'v4'])

st.bar_chart(dt)
st.line_chart(dt)

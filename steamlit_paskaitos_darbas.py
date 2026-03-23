import math

import pandas as pd
import streamlit as st

st.title('Būsto paskolos grąžinimo skaičiuoklė')

st.write('### Įvedami duomenys')
col1, col2 = st.columns(2)
namu_verte = col1.number_input('Namo vertė', min_value=0, value=500000)
pradinis_imokas = col1.number_input('Pradinis įnašas', min_value=0, value=100000)
palukanu_norma = col2.number_input('Palūkanų norma (proc.)', min_value=0.0, value=5.5)
paskolos_term = col2.number_input('Paskolos terminas (metais)', min_value=1, value=30)

# Apskaičiuojame įmokas.
paskolos_suma = namu_verte - pradinis_imokas
menesine_palukanu_norma = (palukanu_norma / 100) / 12
menesiu_skaicius = paskolos_term * 12
menesine_imoka = (
    paskolos_suma
    * (menesine_palukanu_norma * (1 + menesine_palukanu_norma) ** menesiu_skaicius)
    / ((1 + menesine_palukanu_norma) ** menesiu_skaicius - 1)
)

# Parodome įmokų suvestinę.
viso_imoku = menesine_imoka * menesiu_skaicius
viso_palukanu = viso_imoku - paskolos_suma

st.write('### Įmokos')
col1, col2, col3 = st.columns(3)
col1.metric(label='Mėnesinė įmoka', value=f'{menesine_imoka:,.2f} €')
col2.metric(label='Bendra grąžinama suma', value=f'{viso_imoku:,.0f} €')
col3.metric(label='Bendros palūkanos', value=f'{viso_palukanu:,.0f} €')

# Sukuriame mokėjimų grafiką.
grafikas = []
likutis = paskolos_suma

for i in range(1, menesiu_skaicius + 1):
    palukanu_imoka = likutis * menesine_palukanu_norma
    pagrindine_imoka = menesine_imoka - palukanu_imoka
    likutis -= pagrindine_imoka
    metai = math.ceil(i / 12)  # Apskaičiuojame, kurie paskolos metai.
    grafikas.append(
        [
            i,
            menesine_imoka,
            pagrindine_imoka,
            palukanu_imoka,
            likutis,
            metai,
        ]
    )

df = pd.DataFrame(
    grafikas,
    columns=['Mėnuo', 'Įmoka', 'Pagrindinė dalis', 'Palūkanos', 'Likutis', 'Metai'],
)

# Parodome duomenis kaip grafiką.
st.write('### Mokėjimų grafikas')
mokėjimu_df = df[['Metai', 'Likutis']].groupby('Metai').min()
st.line_chart(mokėjimu_df)

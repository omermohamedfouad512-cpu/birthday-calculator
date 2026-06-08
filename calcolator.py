
import streamlit as st
import datetime as dt

# 2. Creating date
birthdate = dt.date(2014, 5, 20)
st.write(f'My birthday is in {birthdate}')
st.write(f'I was born in day {birthdate.day}')
st.write(f'I was born in month {birthdate.month}')
st.write(f'I was born in year {birthdate.year}')

st.divider()
st.header('Today\'s date')
# 3. Displaying today's date
today = dt.date.today()
st.write(f'Today: {today}')
st.write(f'{today.day}/{today.month}/{today.year}')
st.divider()

st.header('Birthdate calculator')
# 4. Taking date input
date = st.date_input(
    label='Enter your birthdate:',
    format='DD/MM/YYYY',
    min_value=dt.date(1900, 1, 1),
    max_value=today
)
age = today.year - date.year
st.write(f'Your age is: {age}')
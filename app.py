import streamlit as st
import pickle
import pandas as pd
import numpy as np
import xgboost
from xgboost import XGBRegressor
import sklearn

pipe = pickle.load(open('D:/work/model.pkl','rb'))

teams = [
    'India',
    'Pakistan',
    'Netherlands',
    'United States of America',
    'Namibia',
    'Zimbabwe',
    'Sri Lanka',
    'Australia',
    'Ireland',
    'Oman',
    'West Indies',
    'Scotland',
    'England',
    'Nepal',
    'Italy',
    'New Zealand',
    'South Africa',
    'United Arab Emirates',
    'Canada'
]

venues = ['Dubai International Cricket Stadium',
 'Harare Sports Club',
 'Al Amerat Cricket Ground Oman Cricket (Ministry Turf 1)',
 'Melbourne Cricket Ground',
 'Eden Park',
 'Sheikh Zayed Stadium',
 'New Wanderers Stadium',
 'R Premadasa Stadium',
 'Sydney Cricket Ground',
 'Pallekele International Cricket Stadium',
 'Newlands',
 'Rawalpindi Cricket Stadium',
 'Tribhuvan University International Cricket Ground, Kirtipur',
 'Westpac Stadium',
 'Queens Sports Club, Bulawayo',
 'Zayed Cricket Stadium, Abu Dhabi',
 'Shere Bangla National Stadium',
 'Gaddafi Stadium, Lahore',
 'R Premadasa Stadium, Colombo',
 'Kingsmead',
 'SuperSport Park',
 'Zahur Ahmed Chowdhury Stadium',
 'Sharjah Cricket Stadium',
 'Old Trafford',
 'Adelaide Oval',
 'Gaddafi Stadium',
 'Wanderers Cricket Ground, Windhoek',
 'Seddon Park',
 'The Rose Bowl',
 "Lord's",
 'Beausejour Stadium, Gros Islet',
 'Kensington Oval, Bridgetown',
 'Hagley Oval, Christchurch',
 'Trent Bridge',
 'Nassau County International Cricket Stadium, New York',
 'Mahinda Rajapaksa International Cricket Stadium, Sooriyawewa',
 'Bay Oval, Mount Maunganui',
 'ICC Academy',
 'Maple Leaf North-West Ground, King City',
 'GMHBA Stadium, South Geelong, Victoria',
 'Sylhet Stadium',
 'Grand Prairie Stadium, Dallas',
 'Sportpark Westvliet, The Hague',
 'Sophia Gardens',
 'Kingsmead, Durban',
 'Perth Stadium',
 'Civil Service Cricket Club, Stormont, Belfast',
 'Castle Avenue, Dublin',
 'Narendra Modi Stadium',
 'Hazelaarweg',
 'Kennington Oval',
 'Kensington Oval, Bridgetown, Barbados']

st.title('Cricket Score Predictor')

col1, col2 = st.columns(2)

with col1:
    batting_team = st.selectbox('Select batting team',sorted(teams))
with col2:
    bowling_team = st.selectbox('Select bowling team', sorted(teams))

venue = st.selectbox('Select venue',sorted(venues))

col3,col4,col5 = st.columns(3)

with col3:
    current_score = st.number_input('Current Score')
with col4:
    overs = st.number_input('Overs done(works for over>5)')
with col5:
    wickets = st.number_input('Wickets lost')

last_five = st.number_input('Runs scored in last 5 overs')

if st.button('Predict Score'):
    balls_left = 120 - (overs*6)
    wickets_left = 10 -wickets
    crr = current_score/overs

    input_df = pd.DataFrame(
     {'batting_team': [batting_team], 'bowling_team': [bowling_team],'venue':venue, 'current_score': [current_score],'balls_left': [balls_left], 'wickets_left': [wickets], 'crr': [crr], 'last_five': [last_five]})
    result = pipe.predict(input_df)

    st.header("Predicted Score - " + str(int(result[0])))

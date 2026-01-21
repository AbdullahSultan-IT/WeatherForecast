import streamlit as st

st.title("Weather Forecast for next days ")
place = st.text_input("Place :")
Days = st.slider("forecast days", min_value=1, max_value=5)
option =  st.selectbox("Select data to veiw ", ("Temperature", "Sky"))
st.subheader(f"{option} for {place} for next {Days} days ")

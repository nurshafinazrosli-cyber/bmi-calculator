import streamlit as st

st.set_page_config(page_title="BMI Calcuator", layout="centered")
st.title("⏲ BMI Calculator")
st.write("Let's calculate your BMI")
st.header("📝 Enter your details.")

h = st.number_input("Height (cm) : ",min_value=90, max_value=220, value=156)
w = st.number_input("Weight (kg) : ",min_value=30, max_value=200, value=57)

st.write("Your Height is : ", h)
st.write("Your Weight is : ", w)

if st.button("Calculate"):
    h_m = h / 100 # converts into meters
    bmi = w / (h_m) **2
    st.success(f"Your BMI is : **{bmi:.2f}**.")

    # Print BMI category
    if bmi < 18.5 :
        c = "Underweight 👎🏼"
        clr = "#F5A795"

    elif 18.5 <= bmi <25.5 :
        c = "Normal weight 👌🏼"
        clr = "#659931"

    elif 25.5 <= bmi <30.5 :
        c = "Over weight 🤏🏼"
        clr = "#EAF777"

    else :
        c = "Obese ‼️"
        clr = "#A80F0F"
    st.markdown(
       f"""
    <div style = "background-color:{clr}; padding:15px; border-radius:10px; text-align:centre"> 
    <h3 style='color:#0D0202;'> Your BMI category is : {c} </h3>
    </div>
       """,
       unsafe_allow_html=True
    )
# Devicces dispay : Right click --> Inspect --> Devices icon --> Dimensions --> Choose the devices
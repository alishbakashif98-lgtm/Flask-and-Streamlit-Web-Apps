import streamlit as st

st.title("Bill Splitter App")
st.write("Easily divide a total bill among friends.")

# Widget 1: Input box for the total bill
bill = st.number_input("Enter Total Bill Amount ($):", min_value=0.0, value=100.0, step=10.0)

# Widget 2: Slider to select the number of people
people = st.slider("Select Number of People:", min_value=1, max_value=10, value=2)

# Button to calculate and display the split amount
if st.button("Calculate Split"):
    per_person = bill / people
    st.success(f"Each person should pay: ${per_person:.2f}")

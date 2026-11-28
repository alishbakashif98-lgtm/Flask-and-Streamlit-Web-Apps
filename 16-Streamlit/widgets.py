import streamlit as st
import pandas as pd

st.title("Streamlit Text Input")
name=st.text_input("Enter your name:")

if name:
    st.write("Hello",name)

age=st.slider("Select your age",0,100,25)

st.write(f"{name} your age is {age} ")



options=['Python','Java','Html',"CSS"]
choice= st.selectbox("Select your favourite language:",options)

st.write(f"Your favourite language is {choice}")


## dataframe

data={
    'Name':['Alishba','Laiba','Areeba'],
    'Age':[21,23,18],
    'City':['Fsd','Lahore','Fsd']
}

df=pd.DataFrame(data)
##st.write(df)
df.to_csv("sampledata.csv")
st.dataframe(df, use_container_width=False)


uploaded_file=st.file_uploader("Choose a CSV file to upload",type='csv')

if uploaded_file is not None:
    
    df=pd.read_csv(uploaded_file)
    st.write(df)




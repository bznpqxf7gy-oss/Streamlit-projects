
import streamlit as st


def calculator(a,b,op):

    if op=='+':
        return(f"Your sum is : {a+b}")
    elif op=='-':
        return(f"Your subtractions is : {a-b}")
    elif op=='*':
        return(f"Your multiplication is : {a*b}")
    elif op=='/':
            return f"Can't divide by zero" if b==0 else a/b 


def percentage(recived,total):
      return f"total can not be zero" if total==0 else (recived/total) * 100 

def bmi(weight, height_cm):
    height_m=height_cm/100
    return weight/ (height_m ** 2)


def petrol_consuption(distanc,mileage):
    return f"Your fuel consuption is " if mileage==0 else distanc/mileage

def milage(distanc,fuel):
    return f"Milage of your vehicle is" if fuel==0 else distanc/fuel


st.title("Multi purpos calculator")
menu= st.sidebar.selectbox(
    "Choose one option",
    ("calculator","percentage","BMI","Mileage","Fuel consuption")
)

if menu == "calculator":
    a=st.number_input("Enter the first number :")
    b=st.number_input("Enter the second number :")
    op=st.selectbox("Enter the operator ", ["+","-","*","/"])

    if st.button("Calculate"):
        st.success(calculator(a,b,op))

elif menu =="percentage":
    r=st.number_input("marks_recived")
    t=st.number_input("total_marks")

    if st.button("calculate"):
        st.success(f"{percentage(r,t):.2f}%")

elif menu =="BMI":
    w=st.number_input("Weight(KG)")
    h=st.number_input("Height(CM)")

    if st.button("calculate"):
        st.success(f"BMI : {bmi(w,h):.2f}" )

elif menu =="Mileage":
    d=st.number_input("Distance(KM)")
    f=st.number_input("Fuel consumed(Liter)")

    if st.button("Calculate mileage"):
        st.success(milage(d,f))

elif menu=="Fuel consuption":
    d=st.number_input("Distance(KM)")
    m=st.number_input("Milage(KM/L)")

    if st.button("Calculate consuption"):
        st.success(petrol_consuption(d,m))
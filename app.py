# siempre colocar "dir" en el terminal para ver que carpetas existen 
#Salir de carpeta	cd ..
#Ejecutar archivo Python	py app.py
import streamlit as st
import funciones as fun
st.title("Aplicacion de funciones")
st.sidebar.image("logo.png")
st.sidebar.title("Parametros")
elementos=st.sidebar.slider("Ingrese la cantidad de elementos",1,100)

capital=st.number_input("Ingrese el Capital : "100,1000)   # 100 es el min valor y 1000 el maximo valor posible
tiempo=st.number_input("Ingrese el tiempo : ",value=12)
tasa_interes=st.number_input("Ingrese la tasa de interes : ")
interes=fun.interes_simple(capital_inicial=capital,tiempo_meses=tiempo,tasa_interes=tasa_interes)
st.write("El interes simple es : ",int(interes))  # interes sera solo entero
 
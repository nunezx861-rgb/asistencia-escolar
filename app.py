import streamlit as st
import pandas as pd

st.title("Plataforma de Control de Asistencia Escolar")
st.write("Registro de asistencia - 3er semestre")

nombre = st.text_input("Nombre del alumno")
grupo = st.selectbox("Grupo", ["3A", "3B", "3C"])
asistencia = st.selectbox("Asistencia", ["Presente", "Falta", "Retardo"])

if st.button("Guardar asistencia"):
    st.success(f"Asistencia guardada: {nombre} - {grupo} - {asistencia}")

st.subheader("Registro guardado")
datos = {
    "Alumno": ["Ana Lopez", "Carlos Ruiz", "Maria Perez"],
    "Grupo": ["3A", "3A", "3B"],
    "Asistencia": ["Presente", "Falta", "Presente"]
}
st.table(pd.DataFrame(datos))

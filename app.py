import streamlit as st
import qrcode

st.title("QR Code Generator")

text = st.text_input("Enter text or URL")

if st.button("Generate QR Code"):
    qr = qrcode.make(text)
    st.image(qr)


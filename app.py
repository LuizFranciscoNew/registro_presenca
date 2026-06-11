import streamlit as st
from PIL import Image
import io

st.set_page_config(page_title="Upload de Imagens", layout="centered")
st.title("Envio de imagens - Streamlit")

st.markdown("Escolha como deseja registrar a presença:")

source = st.radio("Fonte da imagem:", ("Upload", "Webcam"))

if source == "Upload":
    st.markdown("Faça upload de uma ou mais imagens abaixo.")
    uploaded_files = st.file_uploader("Escolha imagens", type=["png", "jpg", "jpeg", "gif"], accept_multiple_files=True)

    if uploaded_files:
        for uploaded_file in uploaded_files:
            bytes_data = uploaded_file.read()
            try:
                image = Image.open(io.BytesIO(bytes_data))
                st.image(image, caption=uploaded_file.name, use_column_width=True)
            except Exception:
                st.warning(f"Não foi possível abrir {uploaded_file.name} como imagem.")
    else:
        st.info("Nenhuma imagem carregada ainda.")

else:  # Webcam
    st.markdown("Tire uma foto com a webcam do seu dispositivo.")
    cam_file = st.camera_input("Fotografar")
    if cam_file is not None:
        try:
            image = Image.open(cam_file)
            st.image(image, caption="Foto da webcam", use_column_width=True)
        except Exception:
            st.warning("Não foi possível processar a imagem da webcam.")

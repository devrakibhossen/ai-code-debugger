import streamlit as st
from api import code_debugger
from PIL import Image

st.header("AI Code Debugger App")
st.divider()

with st.sidebar:
    images = st.file_uploader("Upload your code screenshot",type=["jpg","jpeg","png"],accept_multiple_files=True)
    
    pil_images = []

    for img in images:
        pil_img  = Image.open(img)
        pil_images.append(pil_img)
    
    if images:
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("uploaded image")
            col = st.columns(len(images))
            for i ,img in enumerate(images):
                with col[i]:
                    st.image(img)
    

    selected_option =st.selectbox("Select your debugging type",("Hints","Solution with code"),index=None)

    pressed = st.button("Debug Code",type="primary")

if pressed:
    if not images:
        st.error("Please, Upload at least 1 image")
    if not selected_option:
        st.error("Please, Select your debugging type")

    if images and selected_option:
        st.subheader("Your answer")
        with st.spinner("AI is working for you"):
            answer = code_debugger(pil_images,selected_option)
            st.markdown(answer)
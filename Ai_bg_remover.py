import streamlit as st
import os
from PIL import Image
from rembg import remove
import io

st.title("Ai Background Remover 🌄")

uploadfile=st.file_uploader("upload an image")

if uploadfile:
    img=Image.open(uploadfile)

    st.subheader("Original image")

    

    st.image(img, use_container_width=True)

    if st.button("Remove bg ✨"):
        with st.spinner("Removing background... please wait"):
            output=remove(img)

        st.subheader("Background removed")

        st.image(output)
        

        #converts image into png format
        buf = io.BytesIO()
        output.save(buf, format="PNG")
        byte_im = buf.getvalue()

        # Download button
        st.download_button(
            label="📥 Download Image",
            data=byte_im,
            file_name="background_removed.png",
            mime="image/png"
        )





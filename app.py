import json
import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps

st.title("Tomato Leaf Disease Detector")
model = st.cache_resource(tf.keras.models.load_model)("model.keras")
classes = json.load(open("classes.json"))
file = st.file_uploader("Upload a tomato leaf photo", type=["jpg", "jpeg", "png"])
if file:
    img = ImageOps.exif_transpose(Image.open(file)).convert("RGB")
    st.image(img)
    x = tf.image.resize(np.array(img), (128, 128))[None]
    p = model.predict(x)[0]
    st.subheader(classes[p.argmax()].replace("_", " "))
    st.write(f"Model confidence: {p.max():.0%}")
    st.caption("Only knows tomato leaves. Other images will still get a label.")

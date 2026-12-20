
import base64
from io import BytesIO

import streamlit as st
from PIL import Image

from ui.drawing_canvas import drawing_canvas

st.set_page_config(page_title="Canvas Test")

st.title("DigitLab AI — Canvas Test")

st.write("Draw a digit and click Use Drawing.")

result = drawing_canvas()

if result.submitted:
    image_data = result.submitted.split(",", 1)[1]
    image_bytes = base64.b64decode(image_data)

    image = Image.open(BytesIO(image_bytes)).convert("RGB")

    st.success("Drawing received successfully!")
    st.image(image, caption="Image received by Python", width=280)

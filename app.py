import os
import streamlit as st
import numpy as np
from PIL import Image
import tensorflow as tf
from recommendation import get_recommendation
from carbon_calculator import calculate_carbon_impact

@st.cache_resource
def load_model():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_dir, "model", "crop_residue_model.h5")
    return tf.keras.models.load_model(model_path)

model = load_model()

class_names = ["maize_stover", "paddy_residue", "sugarcane_trash", "wheat_stubble"]

st.title("AI Crop Residue Classifier 🌱")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_container_width=True)

    img = image.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)
    predicted_class = class_names[np.argmax(prediction)]
    confidence = np.max(prediction)

    st.subheader(f"Prediction: {predicted_class.replace('_', ' ').title()}")

    if confidence > 0.75:
        st.success(f"Confidence: {confidence:.2%} ✅")
    elif confidence > 0.50:
        st.warning(f"Confidence: {confidence:.2%} ⚠️ Model is not very sure")
    else:
        st.error(f"Confidence: {confidence:.2%} ❌ Please upload a clearer crop residue image")

    if confidence > 0.50:
        rec = get_recommendation(predicted_class)
        st.subheader("Recommendation")
        st.write(f"**Pathway:** {rec['pathway']}")
        st.caption(rec['reason'])
        st.write(f"**Estimated Market Value:** {rec['market_value']}")

        acres = st.number_input("Enter your farm size (acres)", min_value=1, value=5)

        impact = calculate_carbon_impact(acres)
        st.subheader("Carbon Impact 🌍")
        col1, col2, col3 = st.columns(3)
        col1.metric("Residue Generated", f"{impact['residue_tonnes']} tonnes")
        col2.metric("CO₂ Avoided", f"{impact['co2_avoided']} tonnes")
        col3.metric("Carbon Credit Value", f"₹{impact['credit_value']:,.0f}")
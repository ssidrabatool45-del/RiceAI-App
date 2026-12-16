

import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image, UnidentifiedImageError

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="RiceAI - Rice Variety Classifier",
    page_icon="🌾",
    layout="wide"
)

# ---------------- MODEL INFORMATION ----------------

class_names = [
    "Arborio",
    "Basmati",
    "Ipsala",
    "Jasmine",
    "Karacadag"
]

IMG_SIZE = (224, 224)
CONFIDENCE_THRESHOLD = 70.0

# ---------------- LOAD TRAINED MODEL ----------------

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(
        "improved_rice_cnn.keras"
    )

try:
    model = load_model()
except Exception as e:
    st.error("Unable to load the trained model.")
    st.info("Please check that improved_rice_cnn.keras is in the app folder.")
    st.stop()

# ---------------- APPLICATION TITLE ----------------

st.title("🌾 RiceAI - Rice Variety Classifier")

st.write(
    "An AI-powered application that identifies "
    "five rice varieties using a trained "
    "Convolutional Neural Network (CNN)."
)

st.divider()

# ---------------- SIDEBAR ----------------

st.sidebar.title("About RiceAI")
st.sidebar.write(
    "RiceAI uses deep learning to classify "
    "rice grain images into five varieties."
)

st.sidebar.metric("Test Accuracy", "97.79%")
st.sidebar.metric("Test Loss", "0.0693")
st.sidebar.subheader("Supported Varieties")
for name in class_names:
    st.sidebar.write(f"• {name}")

# ---------------- IMAGE UPLOAD ----------------

st.subheader("📷 Upload a Rice Image")

uploaded_file = st.file_uploader(
    "Choose a rice grain image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file)
        image.verify()

        # Reopen after verification
        uploaded_file.seek(0)
        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded Image",
            width=350
        )

        # ---------------- PREDICTION ----------------

        if st.button("Identify Rice Variety"):

            with st.spinner("Analyzing image..."):

                resized_image = image.resize(
                    IMG_SIZE,
                    Image.Resampling.BILINEAR
                )

                image_array = np.array(resized_image)
                image_array = image_array.astype("float32") / 255.0
                image_array = np.expand_dims(
                    image_array,
                    axis=0
                )

                predictions = model.predict(
                    image_array,
                    verbose=0
                )

                predicted_index = np.argmax(predictions[0])
                predicted_class = class_names[predicted_index]
                confidence = float(
                    predictions[0][predicted_index] * 100
                )

            st.divider()
            st.subheader("Prediction Result")

            if confidence >= CONFIDENCE_THRESHOLD:

                st.success("Prediction completed!")

                st.title(f"🌾 {predicted_class}")

                st.metric(
                    "Prediction Score",
                    f"{confidence:.2f}%"
                )

            else:
                st.warning(
                    "The model is not confident enough "
                    "about this prediction."
                )

                st.write(
                    f"Most likely class: **{predicted_class}**"
                )

                st.metric(
                    "Prediction Score",
                    f"{confidence:.2f}%"
                )

                st.info(
                    "Please upload a clear image of a single "
                    "rice grain variety. This warning does not "
                    "confirm that the image is not rice."
                )

            # ---------------- ALL PREDICTION SCORES ----------------

            st.subheader("Prediction Scores")

            for i, name in enumerate(class_names):

                score = float(predictions[0][i])

                st.write(
                    f"**{name}: {score * 100:.2f}%**"
                )

                st.progress(score)

    except (UnidentifiedImageError, OSError, ValueError):
        st.error(
            "Invalid or damaged image. "
            "Please upload a valid JPG, JPEG or PNG image."
        )

    except Exception as e:
        st.error(
            "Something went wrong while processing the image."
        )
        st.caption(str(e))

# ---------------- ABOUT MODEL ----------------

st.divider()

st.subheader("ℹ️ About the Model")

st.write(
    """
    RiceAI uses a Convolutional Neural Network (CNN)
    trained on the Rice Image Dataset.

    **Model Details:**
    - Model Type: Improved CNN
    - Input Image Size: 224 × 224
    - Number of Classes: 5
    - Dataset Images: 74,703 unique images after exact duplicate removal
    - Test Accuracy: 97.79%
    - Test Loss: 0.0693
    - Optimizer: Adam
    - Data Augmentation: Random Flip, Rotation and Zoom
    """
)

st.caption(
    "Note: Prediction scores are model outputs, not guaranteed probabilities "
    "of correctness. The model has only been trained to classify the five "
    "supported rice varieties."
)

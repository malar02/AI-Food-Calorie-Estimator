import streamlit as st
import tensorflow as tf
import numpy as np
import os
from tensorflow.keras.preprocessing import image

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Food Calorie Estimator",
    page_icon="🍎",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
.main{
    background:#f8f9fa;
}
h1{
    color:#2E8B57;
    text-align:center;
}
.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 0px 15px lightgray;
}
</style>
""", unsafe_allow_html=True)

st.title("🍎 AI Food Calorie Estimator")
st.write("Upload a food image to estimate calories and nutrition.")

# -----------------------------
# Load Model
# -----------------------------
@st.cache_resource
def load_model():
    return tf.keras.models.load_model("model/food_model.h5")

model = load_model()

# -----------------------------
# Load Class Names
# -----------------------------
train_folder = "dataset/train"
class_names = sorted(os.listdir(train_folder))

# -----------------------------
# Nutrition Database
# -----------------------------
nutrition = {

"apple":{"calories":52,"protein":0.3,"carbs":14,"fat":0.2},
"banana":{"calories":89,"protein":1.1,"carbs":23,"fat":0.3},
"beetroot":{"calories":43,"protein":1.6,"carbs":10,"fat":0.2},
"bell pepper":{"calories":31,"protein":1,"carbs":6,"fat":0.3},
"cabbage":{"calories":25,"protein":1.3,"carbs":6,"fat":0.1},
"capsicum":{"calories":20,"protein":0.9,"carbs":4.6,"fat":0.2},
"carrot":{"calories":41,"protein":0.9,"carbs":10,"fat":0.2},
"cauliflower":{"calories":25,"protein":2,"carbs":5,"fat":0.3},
"chilli pepper":{"calories":40,"protein":2,"carbs":9,"fat":0.4},
"corn":{"calories":96,"protein":3.4,"carbs":21,"fat":1.5},
"cucumber":{"calories":16,"protein":0.7,"carbs":3.6,"fat":0.1},
"eggplant":{"calories":25,"protein":1,"carbs":6,"fat":0.2},
"garlic":{"calories":149,"protein":6.4,"carbs":33,"fat":0.5},
"ginger":{"calories":80,"protein":1.8,"carbs":18,"fat":0.8},
"grapes":{"calories":69,"protein":0.7,"carbs":18,"fat":0.2},
"jalepeno":{"calories":29,"protein":0.9,"carbs":6.5,"fat":0.4},
"kiwi":{"calories":61,"protein":1.1,"carbs":15,"fat":0.5},
"lemon":{"calories":29,"protein":1.1,"carbs":9,"fat":0.3},
"lettuce":{"calories":15,"protein":1.4,"carbs":2.9,"fat":0.2},
"mango":{"calories":60,"protein":0.8,"carbs":15,"fat":0.4},
"onion":{"calories":40,"protein":1.1,"carbs":9,"fat":0.1},
"orange":{"calories":47,"protein":0.9,"carbs":12,"fat":0.1},
"paprika":{"calories":282,"protein":14,"carbs":54,"fat":13},
"pear":{"calories":57,"protein":0.4,"carbs":15,"fat":0.1},
"peas":{"calories":81,"protein":5.4,"carbs":14,"fat":0.4},
"pineapple":{"calories":50,"protein":0.5,"carbs":13,"fat":0.1},
"pomegranate":{"calories":83,"protein":1.7,"carbs":19,"fat":1.2},
"potato":{"calories":77,"protein":2,"carbs":17,"fat":0.1},
"raddish":{"calories":16,"protein":0.7,"carbs":3.4,"fat":0.1},
"soy beans":{"calories":446,"protein":36,"carbs":30,"fat":20},
"spinach":{"calories":23,"protein":2.9,"carbs":3.6,"fat":0.4},
"sweetcorn":{"calories":86,"protein":3.2,"carbs":19,"fat":1.2},
"sweetpotato":{"calories":86,"protein":1.6,"carbs":20,"fat":0.1},
"tomato":{"calories":18,"protein":0.9,"carbs":3.9,"fat":0.2},
"turnip":{"calories":28,"protein":0.9,"carbs":6.4,"fat":0.1},
"watermelon":{"calories":30,"protein":0.6,"carbs":8,"fat":0.2}

}

# -----------------------------
# Upload Image
# -----------------------------
uploaded = st.file_uploader(
    "Choose Food Image",
    type=["jpg","jpeg","png"]
)

if uploaded is not None:

    st.image(uploaded, width=350)

    img = image.load_img(uploaded, target_size=(224,224))
    img = image.img_to_array(img)
    img = np.expand_dims(img,0)
    img = img/255.0
        # -----------------------------
    # Predict
    # -----------------------------
    prediction = model.predict(img)

    index = np.argmax(prediction)

    food = class_names[index]

    confidence = float(prediction[0][index] * 100)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Prediction")

        st.success(food.title())

        st.metric("Confidence", f"{confidence:.2f}%")

        st.progress(min(confidence / 100, 1.0))

    with col2:

        st.subheader("Nutrition Facts (Per 100g)")

        if food.lower() in nutrition:

            data = nutrition[food.lower()]

            st.metric("Calories", f"{data['calories']} kcal")

            st.metric("Protein", f"{data['protein']} g")

            st.metric("Carbohydrates", f"{data['carbs']} g")

            st.metric("Fat", f"{data['fat']} g")

        else:

            st.warning("Nutrition information not available.")

# ===================================
# BMI Calculator
# ===================================

st.markdown("---")

st.header("⚖️ BMI Calculator")

col1, col2 = st.columns(2)

with col1:

    weight = st.number_input(
        "Weight (kg)",
        min_value=1.0,
        max_value=300.0,
        value=60.0
    )

with col2:

    height = st.number_input(
        "Height (m)",
        min_value=0.5,
        max_value=2.5,
        value=1.70
    )

if st.button("Calculate BMI"):

    bmi = weight / (height * height)

    st.subheader(f"Your BMI : {bmi:.2f}")

    if bmi < 18.5:

        st.warning("Underweight")

    elif bmi < 25:

        st.success("Normal Weight")

    elif bmi < 30:

        st.warning("Overweight")

    else:

        st.error("Obese")

# ===================================
# Daily Calorie Tracker
# ===================================

st.markdown("---")

st.header("🔥 Daily Calorie Tracker")

goal = st.slider(
    "Daily Calorie Goal",
    1000,
    4000,
    2000
)

consumed = st.number_input(
    "Calories Consumed Today",
    min_value=0,
    max_value=5000,
    value=0
)

remaining = goal - consumed

progress = min(consumed / goal, 1.0)

st.progress(progress)

st.write(f"Consumed : {consumed} kcal")

st.write(f"Goal : {goal} kcal")

if remaining > 0:

    st.info(f"Remaining Calories : {remaining} kcal")

else:

    st.success("Congratulations! Daily goal reached.")

# ===================================
# Footer
# ===================================

st.markdown("---")

st.markdown(
"""
<center>

### 🍎 AI Food Calorie Estimator

Developed using TensorFlow, MobileNetV2 and Streamlit

</center>
""",
unsafe_allow_html=True
)
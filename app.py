import streamlit as st
import pickle
# ------------------------------
# Page Config
# ------------------------------
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="wide"
)

# ------------------------------
# Load Model
# ------------------------------
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# ------------------------------
# Image URLs
# ------------------------------
FAKE_IMG = "https://th.bing.com/th/id/R.25c4f91af9b78161186bb5d58203c6a3?rik=oivww1E46zawew&riu=http%3a%2f%2fspokesman-recorder-np.bobkeller.me%2fwp-content%2fuploads%2f2016%2f12%2f1280x720_61216C00-VRRQT-1024x576.jpg&ehk=K2P0e2MfSYl3J1biV0VjUqIQNedUvOCri%2bRpHRHkxeU%3d&risl=&pid=ImgRaw&r=0"

REAL_IMG = "https://img.freepik.com/premium-vector/real-text-effect_700033-1404.jpg?w=2000"

# ------------------------------
# Custom CSS
# ------------------------------
st.markdown("""
<style>
.title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: #00C9A7;
}
.subtitle {
    text-align: center;
    font-size: 18px;
    color: #BBBBBB;
}
.stButton>button {
    background-color: #00C9A7;
    color: white;
    border-radius: 10px;
    height: 50px;
    width: 200px;
    font-size: 18px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ------------------------------
# Header
# ------------------------------
st.markdown('<div class="title">📰 Fake News Detection System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Check whether the news is Real or Fake using Machine Learning</div>', unsafe_allow_html=True)

st.markdown("---")

# ------------------------------
# Input
# ------------------------------
news_text = st.text_area("✍ Enter News Content", height=200)

# ------------------------------
# Prediction Function
# ------------------------------
def predict_news(text):
    transformed_text = vectorizer.transform([text])
    prediction = model.predict(transformed_text)
    return prediction[0]

# ------------------------------
# Button
# ------------------------------
if st.button("🔍 Analyze News"):

    if news_text.strip() == "":
        st.warning("⚠ Please enter some news text!")
    else:
        with st.spinner("Analyzing..."):
            result = predict_news(news_text)

        st.markdown("---")

        col1, col2 = st.columns(2)

        # ------------------------------
        # Fake News
        # ------------------------------
        if result == 0:
            with col1:
                st.markdown(
                    "<h2 style='color:red;text-align:center;'>🚨 Fake News</h2>",
                    unsafe_allow_html=True
                )
            with col2:
                st.image(FAKE_IMG, use_container_width=True)

        # ------------------------------
        # Real News
        # ------------------------------
        else:
            with col1:
                st.markdown(
                    "<h2 style='color:green;text-align:center;'>✅ Real News</h2>",
                    unsafe_allow_html=True
                )
            with col2:
                st.image(REAL_IMG, use_container_width=True)

# ------------------------------
# Footer (FIXED)
# ------------------------------
st.markdown("---")
st.markdown("<center>Made with ❤️ using Streamlit</center>", unsafe_allow_html=True)
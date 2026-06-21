
import streamlit as st  # type: ignore[import]

# Page configuration
st.set_page_config(
    page_title="Streamlit App",
    page_icon="🚀",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

/* Main app background */ṇ
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to right, #141e30, #243b55);
    color: white;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827;ṇ
}

/* Title styling */
.main-title {
    font-size: 50px;
    color: #00FFD1;
    text-align: center;
    font-weight: bold;
    margin-bottom: 20px;
}

/* Card styling */
.card {
    background-color: rgba(255,255,255,0.1);
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    margin-top: 20px;
    transition: 0.3s;
}

.card:hover {
    transform: scale(1.02);
}

/* Button styling */
.stButton > button {
    background-color: #00FFD1;
    color: black;
    border-radius: 10px;
    height: 50px;
    width: 200px;
    font-size: 18px;
    font-weight: bold;
    border: none;
}

.stButton > button:hover {
    background-color: #00c9a7;
    color: white;
}

/* Input box */
.stTextInput > div > div > input {
    background-color: rgba(255,255,255,0.1);
    color: white;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "About", "Contact"]
)

# Home Page
if page == "Home":

    st.markdown('<div class="main-title">🚀 Streamlit App</div>', unsafe_allow_html=True)

    name = st.text_input("Enter your name")

    if st.button("Submit"):
        st.success(f"Welcome {name} 🎉")

    st.markdown("""
    <div class="card">
        <h2>Custom CSS in Streamlit</h2>
        <p>
            This card is fully styled using CSS.
            You can build beautiful dashboards, portfolios,
            AI apps, and admin panels using Streamlit.
        </p>
    </div>
    """, unsafe_allow_html=True)

# About Page
elif page == "About":

    st.markdown('<div class="main-title">📖 About</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3>Technologies Used</h3>
        <ul>
            <li>Python</li>
            <li>Streamlit</li>
            <li>CSS</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Contact Page
else:

    st.markdown('<div class="main-title">📬 Contact</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3>Contact Information</h3>
        <p>Email: ____@gmail.com</p>
    </div>
    """, unsafe_allow_html=True)
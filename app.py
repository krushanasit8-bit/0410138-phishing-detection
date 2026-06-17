# ============================================================
# PhishGuard: Machine Learning-Based Phishing Email Detection
# MSc Final Year Project
# Presented by: Krusha Nasit
# Professional Streamlit Application
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import re
import string
from pathlib import Path
from textwrap import dedent


# ============================================================
# Page Configuration
# ============================================================

st.set_page_config(
    page_title="PhishGuard | Phishing Email Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# Helper HTML Renderer
# ============================================================

def html(content):
    st.markdown(dedent(content), unsafe_allow_html=True)


# ============================================================
# Custom CSS Styling
# ============================================================

html("""
<style>

/* Hide Streamlit Default Menu */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Main Background */
.stApp {
    background:
        radial-gradient(circle at top left, rgba(244, 114, 182, 0.24), transparent 35%),
        radial-gradient(circle at top right, rgba(251, 146, 60, 0.26), transparent 35%),
        linear-gradient(135deg, #fff7ed 0%, #fdf2f8 46%, #fefce8 100%);
    color: #2b1a1f;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #3b0a2a 0%, #5b123d 45%, #7c2d12 100%);
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.1rem;
    padding-left: 1rem;
    padding-right: 1rem;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

section[data-testid="stSidebar"] .stRadio > div {
    gap: 0.05rem;
}

section[data-testid="stSidebar"] hr {
    margin-top: 0.7rem;
    margin-bottom: 0.7rem;
}

div[data-testid="stSidebarUserContent"] {
    padding-top: 0.8rem;
}

section[data-testid="stSidebar"] .stAlert {
    background-color: rgba(255, 255, 255, 0.11);
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.14);
}

/* Hero Section */
.hero-container {
    padding: 42px;
    border-radius: 28px;
    background: linear-gradient(135deg, #3b0a2a 0%, #831843 48%, #c2410c 100%);
    color: white;
    box-shadow: 0 24px 60px rgba(80, 20, 40, 0.28);
    margin-bottom: 30px;
}

.hero-badge {
    display: inline-block;
    padding: 9px 18px;
    border-radius: 999px;
    background: rgba(255,255,255,0.16);
    border: 1px solid rgba(255,255,255,0.25);
    margin-bottom: 18px;
    font-weight: 700;
    color: #ffedd5;
}

.hero-title {
    font-size: 52px;
    font-weight: 900;
    letter-spacing: -1px;
    margin-bottom: 10px;
}

.hero-subtitle {
    font-size: 19px;
    line-height: 1.65;
    max-width: 1000px;
    color: #fff7ed;
}

/* Section Headings */
.section-title {
    font-size: 31px;
    font-weight: 900;
    color: #3b0a2a;
    margin-top: 25px;
    margin-bottom: 18px;
    letter-spacing: -0.5px;
}

.section-subtitle {
    color: #6b3f2d;
    font-size: 16px;
    line-height: 1.7;
    margin-bottom: 18px;
}

/* Cards */
.glass-card {
    padding: 28px;
    border-radius: 24px;
    background: rgba(255, 255, 255, 0.82);
    border: 1px solid rgba(251, 146, 60, 0.25);
    box-shadow: 0 16px 36px rgba(89, 38, 50, 0.12);
    backdrop-filter: blur(12px);
    margin-bottom: 22px;
    transition: all 0.25s ease-in-out;
}

.glass-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 22px 46px rgba(89, 38, 50, 0.18);
    border: 1px solid rgba(219, 39, 119, 0.35);
}

.metric-card {
    padding: 24px;
    border-radius: 24px;
    background: linear-gradient(135deg, #ffffff 0%, #fff7ed 100%);
    border: 1px solid #fed7aa;
    box-shadow: 0 14px 34px rgba(154, 52, 18, 0.11);
    text-align: center;
    transition: all 0.25s ease-in-out;
    min-height: 150px;
}

.metric-card:hover {
    transform: translateY(-5px) scale(1.01);
    box-shadow: 0 22px 44px rgba(154, 52, 18, 0.18);
    background: linear-gradient(135deg, #fff7ed 0%, #fce7f3 100%);
}

.metric-value {
    font-size: 32px;
    font-weight: 900;
    color: #9d174d;
    margin-bottom: 8px;
}

.metric-label {
    font-size: 15px;
    color: #7c2d12;
    font-weight: 650;
}

/* Result Boxes */
.safe-box {
    padding: 30px;
    border-radius: 26px;
    background: linear-gradient(135deg, #f0fdf4 0%, #bbf7d0 100%);
    border-left: 10px solid #16a34a;
    color: #14532d;
    box-shadow: 0 18px 42px rgba(22, 163, 74, 0.16);
    margin-top: 18px;
    margin-bottom: 18px;
}

.danger-box {
    padding: 30px;
    border-radius: 26px;
    background: linear-gradient(135deg, #fff1f2 0%, #fecdd3 100%);
    border-left: 10px solid #be123c;
    color: #881337;
    box-shadow: 0 18px 42px rgba(190, 18, 60, 0.16);
    margin-top: 18px;
    margin-bottom: 18px;
}

.warning-box {
    padding: 24px;
    border-radius: 22px;
    background: linear-gradient(135deg, #fffbeb 0%, #fed7aa 100%);
    border-left: 8px solid #f97316;
    color: #7c2d12;
    box-shadow: 0 14px 32px rgba(249, 115, 22, 0.13);
    margin-bottom: 18px;
}

/* Tags */
.tag {
    display: inline-block;
    padding: 8px 14px;
    border-radius: 999px;
    background: #fce7f3;
    color: #9d174d;
    font-size: 13px;
    font-weight: 800;
    margin-right: 8px;
    margin-bottom: 8px;
    border: 1px solid #f9a8d4;
}

/* Footer */
.footer-box {
    padding: 20px;
    border-radius: 20px;
    background: linear-gradient(135deg, #3b0a2a 0%, #7c2d12 100%);
    color: white;
    text-align: center;
    margin-top: 35px;
    box-shadow: 0 16px 36px rgba(80, 20, 40, 0.2);
}

/* Buttons */
div.stButton > button {
    width: 100%;
    border-radius: 18px;
    min-height: 56px;
    font-size: 18px;
    font-weight: 800;
    color: white;
    border: none;
    background: linear-gradient(135deg, #9d174d 0%, #be123c 45%, #ea580c 100%);
    box-shadow: 0 14px 30px rgba(190, 18, 60, 0.28);
    transition: all 0.25s ease-in-out;
}

div.stButton > button:hover {
    color: white;
    transform: translateY(-3px);
    background: linear-gradient(135deg, #701a75 0%, #9f1239 48%, #c2410c 100%);
    box-shadow: 0 20px 42px rgba(190, 18, 60, 0.34);
}

/* Input Area */
textarea {
    border-radius: 20px !important;
    border: 1px solid #f9a8d4 !important;
    background-color: #fffaf7 !important;
}

/* Selectbox */
div[data-baseweb="select"] > div {
    border-radius: 16px;
    background-color: #fffaf7;
    border-color: #f9a8d4;
}

/* Native containers styling */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 22px !important;
    border: 1px solid rgba(251, 146, 60, 0.30) !important;
    background: rgba(255, 255, 255, 0.70) !important;
    box-shadow: 0 12px 28px rgba(89, 38, 50, 0.10);
}

</style>
""")


# ============================================================
# File Paths
# ============================================================

MODEL_PATH = Path("phishing_model.pkl")
VECTORIZER_PATH = Path("tfidf_vectorizer.pkl")
METADATA_PATH = Path("model_metadata.pkl")
RESULTS_PATH = Path("model_performance_results.csv")

FIG_CLASS_DIST = Path("figure_1_class_distribution.png")
FIG_MODEL_PERFORMANCE = Path("figure_2_model_performance_comparison.png")
FIG_CONFUSION = Path("figure_3_confusion_matrix.png")
FIG_ROC = Path("figure_4_roc_curve.png")


# ============================================================
# Text Cleaning Function
# Same preprocessing as Google Colab model training
# ============================================================

def clean_email_text(text):
    text = str(text)
    text = text.lower()

    text = re.sub(r"http\S+|www\S+|https\S+", " URL_TOKEN ", text)
    text = re.sub(r"\S+@\S+", " EMAIL_TOKEN ", text)
    text = re.sub(r"<.*?>", " ", text)
    text = re.sub(r"\d+", " NUMBER_TOKEN ", text)

    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()

    return text


# ============================================================
# Load Model Files
# ============================================================

@st.cache_resource
def load_model_files():
    if not MODEL_PATH.exists():
        return None, None, {}, "phishing_model.pkl file is missing."

    if not VECTORIZER_PATH.exists():
        return None, None, {}, "tfidf_vectorizer.pkl file is missing."

    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

    metadata = {}
    if METADATA_PATH.exists():
        metadata = joblib.load(METADATA_PATH)

    return model, vectorizer, metadata, None


model, vectorizer, metadata, loading_error = load_model_files()


# ============================================================
# Prediction and Utility Functions
# ============================================================

def predict_email(email_text):
    cleaned_text = clean_email_text(email_text)
    vectorized_text = vectorizer.transform([cleaned_text])

    prediction = model.predict(vectorized_text)[0]

    if hasattr(model, "predict_proba"):
        confidence = float(model.predict_proba(vectorized_text).max())
    elif hasattr(model, "decision_function"):
        decision_score = model.decision_function(vectorized_text)
        confidence = float(1 / (1 + np.exp(-abs(decision_score[0]))))
    else:
        confidence = None

    label = "Phishing Email" if prediction == 1 else "Legitimate Email"

    return label, confidence, cleaned_text


def load_results_table():
    if RESULTS_PATH.exists():
        try:
            return pd.read_csv(RESULTS_PATH)
        except Exception:
            return None
    return None


def render_hero():
    html("""
    <div class="hero-container">
        <div class="hero-badge">MSc Final Year Project Prototype</div>
        <div class="hero-title">PhishGuard</div>
        <div class="hero-subtitle">
            A professional machine learning-based phishing email detection system that analyses email content,
            extracts text-based features using TF-IDF, and predicts whether a message is phishing or legitimate.
            This prototype is presented by <b>Krusha Nasit</b>.
        </div>
    </div>
    """)


def render_footer():
    html("""
    <div class="footer-box">
        <strong>PhishGuard</strong> — Machine Learning-Based Phishing Detection for Enhancing Email Security<br>
        MSc Final Year Project | Presented by <strong>Krusha Nasit</strong>
    </div>
    """)


def render_missing_files_warning():
    if loading_error is not None:
        html(f"""
        <div class="warning-box">
            <h3>Required Model File Missing</h3>
            <p>{loading_error}</p>
            <p>Please place <b>phishing_model.pkl</b>, <b>tfidf_vectorizer.pkl</b>, and optionally
            <b>model_metadata.pkl</b> in the same folder as app.py.</p>
        </div>
        """)


def display_image_if_available(path, caption):
    if path.exists():
        st.image(str(path), caption=caption, use_container_width=True)
    else:
        st.info(f"{caption} is not available. Add `{path.name}` to the project folder.")


# ============================================================
# Sidebar Navigation
# ============================================================

with st.sidebar:
    st.markdown("## 🛡️ PhishGuard")
    st.caption("Presented by Krusha Nasit")

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📩 Email Prediction",
            "📊 Model Results",
            "🧠 Methodology",
            "ℹ️ About Project"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("### System Status")
    if loading_error is None:
        st.success("Model loaded successfully")
    else:
        st.error("Model files missing")

    st.markdown("### Model Details")
    best_model_name = metadata.get("best_model_name", "Trained ML Model")
    st.write(f"**Model:** {best_model_name}")
    st.write("**Feature Method:** TF-IDF")
    st.write("**Task:** Binary Classification")
    st.write("**Output:** Phishing / Legitimate")


# ============================================================
# Page 1: Dashboard
# ============================================================

if page == "🏠 Dashboard":
    render_hero()
    render_missing_files_warning()

    html("""
    <div class="section-title">Project Dashboard</div>
    <div class="section-subtitle">
        This dashboard summarises the complete phishing email detection prototype. The system combines
        data preprocessing, TF-IDF feature extraction, supervised machine learning and a professional
        Streamlit interface for real-time email text classification.
    </div>
    """)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        html("""
        <div class="metric-card">
            <div class="metric-value">ML</div>
            <div class="metric-label">Supervised Learning</div>
        </div>
        """)

    with c2:
        html("""
        <div class="metric-card">
            <div class="metric-value">TF-IDF</div>
            <div class="metric-label">Feature Extraction</div>
        </div>
        """)

    with c3:
        html("""
        <div class="metric-card">
            <div class="metric-value">2-Class</div>
            <div class="metric-label">Phishing / Legitimate</div>
        </div>
        """)

    with c4:
        html("""
        <div class="metric-card">
            <div class="metric-value">Live</div>
            <div class="metric-label">Interactive Prediction</div>
        </div>
        """)

    html('<div class="section-title">System Workflow</div>')

    w1, w2, w3 = st.columns(3)

    with w1:
        html("""
        <div class="glass-card">
            <h3>1. Email Input</h3>
            <p>The user enters or pastes email content into the application interface.</p>
            <span class="tag">Input</span>
            <span class="tag">Email Text</span>
        </div>
        """)

    with w2:
        html("""
        <div class="glass-card">
            <h3>2. Text Processing</h3>
            <p>The system cleans the message and converts it into TF-IDF numerical features.</p>
            <span class="tag">Cleaning</span>
            <span class="tag">TF-IDF</span>
        </div>
        """)

    with w3:
        html("""
        <div class="glass-card">
            <h3>3. Prediction</h3>
            <p>The trained machine learning model predicts whether the email is phishing or legitimate.</p>
            <span class="tag">Classification</span>
            <span class="tag">Security Output</span>
        </div>
        """)

    html('<div class="section-title">Quick Demo</div>')

    demo_email = st.text_area(
        "Try a short email message:",
        value="Your account has been locked. Click this link immediately to verify your password.",
        height=130
    )

    if st.button("Run Quick Prediction"):
        if loading_error is not None:
            st.error("Model files are missing. Please add the saved model and vectorizer files.")
        elif demo_email.strip() == "":
            st.warning("Please enter email text.")
        else:
            label, confidence, _ = predict_email(demo_email)

            if label == "Phishing Email":
                html("""
                <div class="danger-box">
                    <h2>🔴 Prediction: Phishing Email</h2>
                    <p>This message contains suspicious patterns that may indicate phishing intent.</p>
                </div>
                """)
            else:
                html("""
                <div class="safe-box">
                    <h2>🟢 Prediction: Legitimate Email</h2>
                    <p>This message appears legitimate according to the trained model.</p>
                </div>
                """)

            if confidence is not None:
                st.progress(min(confidence, 1.0))
                st.write(f"**Confidence:** {confidence * 100:.2f}%")

    render_footer()


# ============================================================
# Page 2: Email Prediction
# ============================================================

elif page == "📩 Email Prediction":
    render_hero()
    render_missing_files_warning()

    html("""
    <div class="section-title">Email Phishing Detection</div>
    <div class="section-subtitle">
        Paste an email message below. The trained model will analyse the message text and classify it
        as either phishing or legitimate.
    </div>
    """)

    left, right = st.columns([2, 1])

    with right:
        html("""
        <div class="glass-card">
            <h3>What the Model Analyses</h3>
            <p>The system analyses textual patterns, urgency, suspicious wording, links, numbers and
            other terms learned from the training dataset.</p>
            <span class="tag">Cybersecurity</span>
            <span class="tag">Email Security</span>
            <span class="tag">ML</span>
        </div>
        """)

        html("""
        <div class="glass-card">
            <h3>Important Reminder</h3>
            <p>A legitimate prediction does not guarantee that an email is completely safe. Users should
            still verify unexpected links, attachments, payment requests and password prompts.</p>
        </div>
        """)

    with left:
        sample_option = st.selectbox(
            "Choose an example or write your own email:",
            [
                "Write my own email",
                "Example 1: Phishing email",
                "Example 2: Legitimate work email",
                "Example 3: Prize scam email",
                "Example 4: Normal billing notification"
            ]
        )

        if sample_option == "Example 1: Phishing email":
            default_text = (
                "Dear customer, your online banking account has been temporarily suspended due to unusual activity. "
                "Please click the verification link immediately and confirm your username, password and security details."
            )
        elif sample_option == "Example 2: Legitimate work email":
            default_text = (
                "Hello team, please find attached the agenda for tomorrow's project meeting. "
                "The meeting will focus on implementation progress, testing updates and report preparation."
            )
        elif sample_option == "Example 3: Prize scam email":
            default_text = (
                "Congratulations! You have won a cash prize. To claim your reward, send your bank account information "
                "and personal identification details within the next 24 hours."
            )
        elif sample_option == "Example 4: Normal billing notification":
            default_text = (
                "Your monthly utility bill is now available in your account dashboard. "
                "Please log in through the official website to view the bill details."
            )
        else:
            default_text = ""

        email_input = st.text_area(
            "Enter email content:",
            value=default_text,
            height=280,
            placeholder="Paste full email content here..."
        )

        analyse_clicked = st.button("Analyse Email")

        if analyse_clicked:
            if loading_error is not None:
                st.error("Model files are missing. Please add phishing_model.pkl and tfidf_vectorizer.pkl.")
            elif email_input.strip() == "":
                st.warning("Please enter email text before analysis.")
            else:
                label, confidence, cleaned_text = predict_email(email_input)

                html('<div class="section-title">Prediction Result</div>')

                if label == "Phishing Email":
                    html("""
                    <div class="danger-box">
                        <h2>🔴 Prediction: Phishing Email</h2>
                        <p>
                            The submitted email contains patterns commonly associated with phishing or suspicious
                            communication. Avoid clicking links, downloading attachments or sharing personal information.
                        </p>
                    </div>
                    """)
                else:
                    html("""
                    <div class="safe-box">
                        <h2>🟢 Prediction: Legitimate Email</h2>
                        <p>
                            The submitted email appears legitimate according to the trained machine learning model.
                            However, unexpected messages should still be reviewed carefully.
                        </p>
                    </div>
                    """)

                if confidence is not None:
                    st.markdown("### Model Confidence")
                    st.progress(min(confidence, 1.0))
                    st.write(f"**Confidence Score:** {confidence * 100:.2f}%")

                with st.expander("View cleaned text used by the model"):
                    st.write(cleaned_text)

                with st.expander("Recommended Security Actions"):
                    if label == "Phishing Email":
                        st.markdown("""
                        - Do not click links in the message.
                        - Do not download unexpected attachments.
                        - Do not provide passwords, payment details or personal information.
                        - Verify the sender through an official communication channel.
                        - Report the email to the organisation's IT or security team.
                        """)
                    else:
                        st.markdown("""
                        - The email appears safe according to the model.
                        - Still verify unexpected links and attachments.
                        - Use official websites rather than links in suspicious messages.
                        - Be cautious if the email asks for payment, credentials or urgent action.
                        """)

    render_footer()


# ============================================================
# Page 3: Model Results
# ============================================================

elif page == "📊 Model Results":
    render_hero()

    html("""
    <div class="section-title">Model Results and Evaluation</div>
    <div class="section-subtitle">
        This page presents the model evaluation evidence generated during the Google Colab training stage.
        The table and figures can be used in the final report.
    </div>
    """)

    results_df = load_results_table()

    if results_df is not None:
        st.markdown("### Model Performance Table")
        st.dataframe(results_df, use_container_width=True)

        metric_cols = [c for c in ["Accuracy", "Precision", "Recall", "F1-Score"] if c in results_df.columns]

        if "Model" in results_df.columns and metric_cols:
            st.markdown("### Interactive Performance Summary")
            selected_metric = st.selectbox("Select metric to visualise:", metric_cols)

            chart_df = results_df[["Model", selected_metric]].copy()
            chart_df = chart_df.sort_values(by=selected_metric, ascending=False)

            st.bar_chart(chart_df.set_index("Model"), use_container_width=True)

            best_row = chart_df.iloc[0]

            html(f"""
            <div class="glass-card">
                <h3>Best Model Based on {selected_metric}</h3>
                <p><b>{best_row['Model']}</b> achieved the highest {selected_metric} score of
                <b>{best_row[selected_metric]:.4f}</b>.</p>
            </div>
            """)
    else:
        st.info("model_performance_results.csv is not available. Add this file from Google Colab to show the results table.")

    html('<div class="section-title">Evaluation Figures</div>')

    f1, f2 = st.columns(2)
    with f1:
        display_image_if_available(FIG_CLASS_DIST, "Figure 1: Class Distribution of Phishing and Legitimate Emails")
    with f2:
        display_image_if_available(FIG_MODEL_PERFORMANCE, "Figure 2: Machine Learning Model Performance Comparison")

    f3, f4 = st.columns(2)
    with f3:
        display_image_if_available(FIG_CONFUSION, "Figure 3: Confusion Matrix of the Best Model")
    with f4:
        display_image_if_available(FIG_ROC, "Figure 4: ROC Curve of the Best Model")

    html("""
    <div class="glass-card">
        <h3>Evaluation Explanation</h3>
        <p>
            Accuracy shows the overall number of correct predictions. Precision shows how many predicted phishing
            emails were actually phishing. Recall shows how many real phishing emails were correctly detected.
            F1-score balances precision and recall, making it useful for selecting the final model.
        </p>
    </div>
    """)

    render_footer()


# ============================================================
# Page 4: Methodology
# ============================================================

elif page == "🧠 Methodology":
    render_hero()

    html("""
    <div class="section-title">Project Methodology</div>
    <div class="section-subtitle">
        The methodology follows an applied machine learning development process. The model is trained in Google
        Colab and integrated into a Streamlit prototype developed in Visual Studio Code.
    </div>
    """)

    m1, m2 = st.columns(2)

    with m1:
        html("""
        <div class="glass-card">
            <h3>1. Dataset Collection</h3>
            <p>A public phishing email dataset is used to reduce privacy risks associated with real personal emails.</p>
            <span class="tag">Public Dataset</span>
            <span class="tag">Ethical Use</span>
        </div>
        """)

        html("""
        <div class="glass-card">
            <h3>2. Data Preprocessing</h3>
            <p>Email text is cleaned through lowercasing, URL replacement, HTML removal, number replacement,
            punctuation removal and whitespace normalisation.</p>
            <span class="tag">Cleaning</span>
            <span class="tag">Normalisation</span>
        </div>
        """)

        html("""
        <div class="glass-card">
            <h3>3. Feature Extraction</h3>
            <p>TF-IDF converts email text into numerical features suitable for machine learning classification.</p>
            <span class="tag">TF-IDF</span>
            <span class="tag">Text Mining</span>
        </div>
        """)

    with m2:
        html("""
        <div class="glass-card">
            <h3>4. Model Training</h3>
            <p>Multiple supervised learning models are trained and compared using the same feature set.</p>
            <span class="tag">Training</span>
            <span class="tag">Comparison</span>
        </div>
        """)

        html("""
        <div class="glass-card">
            <h3>5. Evaluation</h3>
            <p>The models are evaluated using accuracy, precision, recall, F1-score, confusion matrix and ROC curve.</p>
            <span class="tag">Evaluation</span>
            <span class="tag">Metrics</span>
        </div>
        """)

        html("""
        <div class="glass-card">
            <h3>6. Prototype Development</h3>
            <p>The selected model and vectorizer are integrated into a Streamlit application for real-time prediction.</p>
            <span class="tag">Streamlit</span>
            <span class="tag">Prototype</span>
        </div>
        """)

    html("""
    <div class="glass-card">
        <h3>End-to-End Pipeline</h3>
        <p>
            Email Dataset → Text Cleaning → TF-IDF Vectorisation → Model Training → Model Evaluation →
            Best Model Selection → Model Saving → Streamlit Integration → User Prediction
        </p>
    </div>
    """)

    render_footer()


# ============================================================
# Page 5: About Project
# Native Streamlit Version to Avoid Raw HTML Display Error
# ============================================================

elif page == "ℹ️ About Project":
    render_hero()

    st.markdown('<div class="section-title">About the Project</div>', unsafe_allow_html=True)

    with st.container(border=True):
        st.subheader("Project Title")
        st.write("**Machine Learning-Based Phishing Detection for Enhancing Email Security**")

        st.subheader("Presented by")
        st.write("**Krusha Nasit**")

        st.subheader("Project Level")
        st.write("MSc Final Year Project")

        st.subheader("Project Domain")
        st.write("Cybersecurity, Email Security, Machine Learning and Text Classification")

    st.markdown('<div class="section-title">Project Aim</div>', unsafe_allow_html=True)

    with st.container(border=True):
        st.write(
            "The aim of this project is to design, implement and evaluate a machine "
            "learning-based phishing email detection system that can classify email "
            "text as phishing or legitimate. The prototype demonstrates how supervised "
            "learning and text feature extraction can support email security decision-making."
        )

    st.markdown('<div class="section-title">Project Objectives</div>', unsafe_allow_html=True)

    obj_col1, obj_col2 = st.columns(2)

    with obj_col1:
        with st.container(border=True):
            st.subheader("Technical Objectives")
            st.markdown(
                """
                - Collect and prepare a public phishing email dataset.
                - Clean and preprocess email text.
                - Extract features using TF-IDF.
                - Train multiple machine learning models.
                - Select the best-performing classifier.
                """
            )

    with obj_col2:
        with st.container(border=True):
            st.subheader("Evaluation and Prototype Objectives")
            st.markdown(
                """
                - Evaluate models using classification metrics.
                - Generate result tables and graphs.
                - Develop a working Streamlit prototype.
                - Provide user-facing prediction output.
                - Discuss ethical and privacy considerations.
                """
            )

    st.markdown('<div class="section-title">System Features</div>', unsafe_allow_html=True)

    fcol1, fcol2, fcol3 = st.columns(3)

    with fcol1:
        with st.container(border=True):
            st.subheader("Machine Learning")
            st.write("The system uses a trained supervised learning model for phishing email classification.")

    with fcol2:
        with st.container(border=True):
            st.subheader("TF-IDF Features")
            st.write("Email text is transformed into numerical features using TF-IDF vectorisation.")

    with fcol3:
        with st.container(border=True):
            st.subheader("Interactive Prototype")
            st.write("The Streamlit interface allows users to test email messages in real time.")

    st.markdown('<div class="section-title">Ethical and Practical Notes</div>', unsafe_allow_html=True)

    st.warning(
        "This prototype is developed for academic demonstration. It uses public or "
        "de-identified data and does not collect real user emails. The prediction "
        "should be considered as decision support and not as a complete replacement "
        "for professional email security tools."
    )

    render_footer()
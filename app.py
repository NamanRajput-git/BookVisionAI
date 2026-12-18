import base64
import os

import requests
import streamlit as st


BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(
    page_title="BookVision",
    page_icon="B",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=DM+Serif+Display&display=swap');

    :root {
        --ink: #172824;
        --muted: #64736d;
        --paper: #f3f6f2;
        --surface: #ffffff;
        --line: #d7dfd9;
        --forest: #1d4b3c;
        --citron: #d8eb79;
        --rust: #bd624a;
    }

    .stApp,
    [data-testid="stAppViewContainer"] {
        background-color: var(--paper);
        background-image:
            linear-gradient(rgba(29, 75, 60, 0.025) 1px, transparent 1px),
            linear-gradient(90deg, rgba(29, 75, 60, 0.025) 1px, transparent 1px);
        background-size: 40px 40px;
        color: var(--ink);
    }

    .stApp::before {
        display: none;
    }

    html,
    body,
    [class*="css"] {
        font-family: "DM Sans", "Segoe UI", sans-serif;
        color: var(--ink);
    }

    .main .block-container {
        max-width: 1180px;
        padding: 1.5rem 2.25rem 4rem;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    button[data-testid="collapsedControl"] {
        display: none;
    }

    .topline {
        display: flex;
        align-items: center;
        justify-content: space-between;
        min-height: 36px;
        border-bottom: 1px solid var(--line);
        color: var(--muted);
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.08em;
    }

    .wordmark {
        color: var(--forest);
        font-size: 0.82rem;
    }

    .intro {
        padding: 2.25rem 0 2rem;
    }

    .eyebrow,
    .section-kicker {
        margin: 0 0 0.55rem;
        color: var(--rust);
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }

    .intro h1 {
        margin: 0;
        color: var(--ink);
        font-family: "DM Serif Display", Georgia, serif;
        font-size: 3rem;
        font-weight: 400;
        line-height: 1.05;
    }

    .intro-copy {
        margin: 0.6rem 0 0;
        color: var(--muted);
        font-size: 0.98rem;
    }

    .section-title {
        display: flex;
        align-items: baseline;
        gap: 0.7rem;
        margin-bottom: 1rem;
        border-bottom: 1px solid var(--line);
        padding-bottom: 0.65rem;
    }

    .section-number {
        color: var(--rust);
        font-size: 0.7rem;
        font-weight: 700;
    }

    .section-title h2 {
        margin: 0;
        color: var(--ink);
        font-size: 1rem;
        font-weight: 600;
    }

    .stTextInput label,
    .stFileUploader label {
        color: var(--ink) !important;
        font-size: 0.84rem !important;
        font-weight: 600 !important;
    }

    .stTextInput input {
        min-height: 2.8rem;
        border: 1px solid var(--line);
        border-radius: 4px;
        background: var(--surface);
        color: var(--ink);
    }

    .stTextInput input:focus {
        border-color: var(--forest);
        box-shadow: 0 0 0 1px var(--forest);
    }

    div[data-testid="stFileUploaderDropzone"] {
        min-height: 180px;
        border: 1px dashed #9eaea4;
        border-radius: 4px;
        background: rgba(255, 255, 255, 0.72);
    }

    div[data-testid="stFileUploaderDropzone"] button {
        border: 1px solid var(--forest);
        border-radius: 4px;
        color: var(--forest);
        background: var(--surface);
    }

    .stButton > button {
        min-height: 2.9rem;
        border: 1px solid var(--forest);
        border-radius: 4px;
        background: var(--forest);
        color: #ffffff;
        font-size: 0.9rem;
        font-weight: 600;
        box-shadow: none;
        transition: background-color 140ms ease, color 140ms ease;
    }

    .stButton > button:hover {
        border-color: var(--citron);
        background: var(--citron);
        color: var(--ink);
        box-shadow: none;
        transform: none;
    }

    .input-note {
        margin: 1.25rem 0 1.5rem;
        color: var(--muted);
        font-size: 0.78rem;
        line-height: 1.5;
    }

    .stImage img {
        border: 1px solid var(--line);
        border-radius: 4px;
    }

    .results-heading {
        margin: 2.75rem 0 1.25rem;
        border-top: 1px solid var(--line);
        padding-top: 1.5rem;
    }

    .results-heading h2 {
        margin: 0;
        color: var(--ink);
        font-family: "DM Serif Display", Georgia, serif;
        font-size: 1.8rem;
        font-weight: 400;
    }

    .analysis-copy {
        color: var(--ink);
        font-size: 0.95rem;
        line-height: 1.7;
    }

    div[data-testid="stMetric"] {
        border-top: 1px solid var(--line);
        padding: 0.8rem 0 0.4rem;
    }

    div[data-testid="stMetric"] label {
        color: var(--muted);
    }

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: var(--ink);
    }

    div[data-testid="stExpander"] {
        border: 1px solid var(--line);
        border-radius: 4px;
        background: rgba(255, 255, 255, 0.64);
    }

    hr {
        border-color: var(--line);
    }

    @media (max-width: 760px) {
        .main .block-container {
            padding: 1rem 1rem 2.5rem;
        }

        .intro {
            padding: 1.7rem 0 1.5rem;
        }

        .intro h1 {
            font-size: 2.35rem;
        }

        div[data-testid="stHorizontalBlock"] {
            flex-direction: column;
            gap: 1rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="topline"><span class="wordmark">BOOKVISION</span>'
    '<span>PAGE / IMAGE STUDIO</span></div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="intro"><p class="eyebrow">A STORY IN TWO FRAMES</p>'
    '<h1>BookVision</h1><p class="intro-copy">From printed page to imagined scene.</p></div>',
    unsafe_allow_html=True,
)

source_col, details_col = st.columns([1.15, 0.85], gap="large")

with source_col:
    st.markdown(
        '<div class="section-title"><span class="section-number">01</span>'
        '<h2>Source page</h2></div>',
        unsafe_allow_html=True,
    )
    image = st.file_uploader(
        "Choose a page image",
        type=["jpg", "jpeg", "png", "webp"],
        help="Upload a photo or scan of a book page.",
    )
    if image is not None:
        st.image(image, use_column_width=True)

with details_col:
    st.markdown(
        '<div class="section-title"><span class="section-number">02</span>'
        '<h2>Book details</h2></div>',
        unsafe_allow_html=True,
    )
    book = st.text_input("Book title", placeholder="e.g., Anna Karenina")
    author = st.text_input("Author", placeholder="e.g., Leo Tolstoy")
    st.markdown(
        '<p class="input-note">Book details help ground the scene in its original setting and era.</p>',
        unsafe_allow_html=True,
    )
    generate_btn = st.button(
        "Generate illustration",
        type="primary",
        use_container_width=True,
    )

if generate_btn and image is None:
    st.warning("Choose a page image to continue.")
elif generate_btn:
    with st.spinner("Reading the page and composing the scene…"):
        try:
            response = requests.post(
                f"{BACKEND_URL}/process-page/",
                params={"book_name": book, "author_name": author},
                files={"file": image},
                timeout=120,
            )

            if response.status_code != 200:
                st.error(f"Error {response.status_code}: {response.text}")
            else:
                data = response.json()
                st.markdown(
                    '<div class="results-heading"><p class="section-kicker">03 / RESULT</p>'
                    '<h2>Scene interpretation</h2></div>',
                    unsafe_allow_html=True,
                )
                image_col, analysis_col = st.columns([1.05, 0.95], gap="large")

                with image_col:
                    if data.get("image"):
                        image_bytes = base64.b64decode(data["image"])
                        st.image(image_bytes, use_column_width=True)
                    else:
                        st.info("The illustration is not available yet.")

                with analysis_col:
                    st.markdown("#### Page analysis")
                    st.markdown(
                        f'<div class="analysis-copy">{data.get("summary", "No summary available")}</div>',
                        unsafe_allow_html=True,
                    )

                    metric_col1, metric_col2 = st.columns(2)
                    with metric_col1:
                        confidence = data.get("ocr_confidence", 0)
                        st.metric(
                            "OCR confidence",
                            f"{confidence:.1%}",
                            delta="Good" if confidence > 0.7 else "Low",
                        )
                    with metric_col2:
                        evaluation = data.get("evaluation", {})
                        faithfulness = evaluation.get("faithfulness_score", 0)
                        hallucination = evaluation.get("hallucination", False)
                        st.metric(
                            "Faithfulness",
                            f"{faithfulness}/5",
                            delta="Review" if hallucination else "Grounded",
                        )

                with st.expander("View image prompt"):
                    st.code(data.get("image_prompt", ""), language=None)

        except requests.exceptions.Timeout:
            st.error("The request timed out. Image generation may take longer than expected.")
        except requests.exceptions.RequestException as error:
            st.error(f"Could not reach the image service: {error}")
        except Exception as error:
            st.error(f"Unable to process this page: {error}")

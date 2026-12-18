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

if "generated_result" not in st.session_state:
    st.session_state.generated_result = None

header_col, theme_col = st.columns([1, 0.23], gap="large")
with header_col:
    st.markdown(
        '<div class="masthead"><span class="brand-mark">B</span>'
        '<span class="wordmark">BOOKVISION</span>'
        '<span class="masthead-note">VISUAL READING ROOM</span></div>',
        unsafe_allow_html=True,
    )
with theme_col:
    light_theme = st.toggle("Light theme", key="light_theme")

if light_theme:
    palette = {
        "background": "#EDF1EB",
        "surface": "#F8FAF7",
        "canvas": "#E2E9E2",
        "foreground": "#151D19",
        "muted": "#536159",
        "line": "#C8D2CA",
        "accent": "#356D54",
        "accent-ink": "#FFFFFF",
        "amber": "#765A16",
        "control": "#FFFFFF",
    }
else:
    palette = {
        "background": "#151D19",
        "surface": "#1C2620",
        "canvas": "#101612",
        "foreground": "#EDF1EB",
        "muted": "#B2BDB4",
        "line": "#39453D",
        "accent": "#8ED0B5",
        "accent-ink": "#151D19",
        "amber": "#D9B65E",
        "control": "#1C2620",
    }

theme_variables = "\n".join(
    f"--{name}: {value};" for name, value in palette.items()
)
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=DM+Sans:wght@400;500;600;700&display=swap');

    :root {{
        {theme_variables}
        color-scheme: {"light" if light_theme else "dark"};
    }}

    html, body, [class*="css"] {{
        font-family: "DM Sans", "Segoe UI", sans-serif;
        color: var(--foreground);
    }}

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {{
        background: var(--background);
        color: var(--foreground);
    }}

    .main .block-container {{
        max-width: 1500px;
        padding: 5rem 2.5rem 3rem;
    }}

    header[data-testid="stHeader"] {{
        background: transparent;
    }}

    .masthead {{
        display: flex;
        align-items: center;
        min-height: 2.5rem;
        gap: 0.7rem;
        border-bottom: 1px solid var(--line);
        color: var(--muted);
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.09em;
    }}

    .brand-mark {{
        display: grid;
        width: 1.7rem;
        aspect-ratio: 1;
        place-items: center;
        border: 1px solid var(--accent);
        color: var(--accent);
        font-family: "Cormorant Garamond", Georgia, serif;
        font-size: 1.15rem;
        font-weight: 600;
        letter-spacing: 0;
    }}

    .wordmark {{
        color: var(--foreground);
    }}

    .masthead-note {{
        margin-left: auto;
        font-size: 0.62rem;
        font-weight: 500;
    }}

    label[data-baseweb="checkbox"] [data-testid="stMarkdownContainer"] p {{
        color: var(--muted);
        font-size: 0.76rem;
    }}

    label[data-baseweb="checkbox"] > div:first-child {{
        border-color: var(--line) !important;
        background-color: var(--line) !important;
    }}

    label[data-baseweb="checkbox"]:has(input[aria-checked="true"]) > div:first-child {{
        border-color: var(--accent) !important;
        background-color: var(--accent) !important;
    }}

    .intro {{
        padding: 1.8rem 0 1.55rem;
    }}

    .eyebrow,
    .rail-kicker,
    .canvas-status {{
        margin: 0 0 0.45rem;
        color: var(--amber);
        font-size: 0.66rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
    }}

    .intro h1,
    .canvas-empty h2,
    .rail-title {{
        margin: 0;
        color: var(--foreground);
        font-family: "Cormorant Garamond", Georgia, serif;
        font-weight: 500;
    }}

    .intro h1 {{
        font-size: 3.25rem;
        line-height: 0.95;
    }}

    .intro-copy {{
        margin: 0.4rem 0 0;
        color: var(--muted);
        font-size: 0.88rem;
    }}

    .canvas-status {{
        margin: 0 0 0.8rem;
        color: var(--accent);
    }}

    .canvas-empty {{
        display: flex;
        min-height: min(66vh, 720px);
        flex-direction: column;
        align-items: center;
        justify-content: center;
        background: var(--canvas);
        text-align: center;
    }}

    .canvas-empty .canvas-index {{
        color: var(--amber);
        font-size: 0.66rem;
        font-weight: 700;
        letter-spacing: 0.1em;
    }}

    .canvas-empty h2 {{
        margin-top: 0.7rem;
        font-size: 3rem;
        line-height: 0.95;
    }}

    .canvas-empty p {{
        margin: 0.8rem 0 0;
        color: var(--muted);
        font-size: 0.85rem;
    }}

    div[data-testid="stImage"] {{
        display: flex;
        min-height: 4rem;
        align-items: center;
        justify-content: center;
        background: var(--canvas);
    }}

    div[data-testid="stImage"] img {{
        width: 100%;
        max-height: 72vh;
        border: 0;
        border-radius: 0;
        object-fit: contain;
    }}

    .rail-kicker {{
        margin: 0 0 0.7rem;
        color: var(--accent);
    }}

    .rail-title {{
        margin: 1.7rem 0 0.65rem;
        border-top: 1px solid var(--line);
        padding-top: 0.8rem;
        font-size: 1.65rem;
        line-height: 1;
    }}

    .stTextInput label,
    .stFileUploader label {{
        color: var(--foreground) !important;
        font-size: 0.78rem !important;
        font-weight: 600 !important;
    }}

    .stTextInput input {{
        min-height: 2.7rem;
        border: 1px solid var(--line);
        border-radius: 3px;
        background: var(--control);
        color: var(--foreground);
    }}

    .stTextInput input:focus {{
        border-color: var(--accent);
        box-shadow: 0 0 0 1px var(--accent);
    }}

    [data-testid="stFileUploaderDropzone"] {{
        min-height: 110px;
        border: 1px dashed var(--line);
        border-radius: 3px;
        background: transparent;
        color: var(--muted);
    }}

    [data-testid="stFileUploaderDropzone"] button {{
        min-width: max-content;
        white-space: nowrap;
        border: 1px solid var(--line);
        border-radius: 3px;
        background: transparent;
        color: var(--muted);
    }}

    [data-testid="stFileUploaderDropzone"] button:hover {{
        border-color: var(--accent);
        color: var(--foreground);
    }}

    .stButton > button {{
        min-height: 2.8rem;
        border: 1px solid var(--accent);
        border-radius: 3px;
        background: var(--accent);
        color: var(--accent-ink);
        font-size: 0.84rem;
        font-weight: 700;
        box-shadow: none;
        transition: background-color 140ms ease, border-color 140ms ease;
    }}

    .stButton > button:hover {{
        border-color: var(--amber);
        background: var(--amber);
        color: var(--foreground);
        box-shadow: none;
        transform: none;
    }}

    button:focus-visible,
    input:focus-visible {{
        outline: 2px solid var(--amber);
        outline-offset: 2px;
    }}

    div[data-testid="stMetric"] {{
        border-top: 1px solid var(--line);
        padding: 0.65rem 0 0.35rem;
    }}

    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] [data-testid="stMetricDelta"] {{
        color: var(--muted);
    }}

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
        color: var(--foreground);
    }}

    div[data-testid="stExpander"] {{
        border: 0;
        border-top: 1px solid var(--line);
        border-radius: 0;
        background: transparent;
        color: var(--foreground);
    }}

    hr {{
        border-color: var(--line);
    }}

    @media (max-width: 1100px) {{
        div[data-testid="stHorizontalBlock"]:has([data-testid="stFileUploader"]) {{
            flex-direction: column;
            gap: 1rem;
        }}

        div[data-testid="stHorizontalBlock"]:has([data-testid="stFileUploader"]) > div[data-testid="column"] {{
            width: 100% !important;
            flex: 1 1 100% !important;
        }}
    }}

    @media (max-width: 760px) {{
        .main .block-container {{
            padding: 4.5rem 1rem 2rem;
        }}

        .intro {{
            padding: 1.5rem 0 1.2rem;
        }}

        .intro h1 {{
            font-size: 2.7rem;
        }}

        div[data-testid="stHorizontalBlock"] {{
            flex-direction: column;
            gap: 1rem;
        }}

        div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {{
            width: 100% !important;
            flex: 1 1 100% !important;
        }}

        .canvas-empty {{
            min-height: 45vh;
        }}

        .canvas-empty h2 {{
            font-size: 2.5rem;
        }}

        div[data-testid="stImage"] img {{
            max-height: 58vh;
        }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="intro"><p class="eyebrow">THE GALLERY AFTER HOURS</p>'
    '<h1>BookVision</h1><p class="intro-copy">The visual reading room.</p></div>',
    unsafe_allow_html=True,
)

result = st.session_state.generated_result
request_error = None

with st.container():
    canvas_col, rail_col = st.columns([2.6, 1], gap="large")

    with canvas_col:
        canvas_slot = st.empty()

    with rail_col:
        st.markdown('<p class="rail-kicker">01 / THE SOURCE</p>', unsafe_allow_html=True)
        image = st.file_uploader(
            "Page image",
            type=["jpg", "jpeg", "png", "webp"],
        )
        book = st.text_input("Book title", placeholder="Anna Karenina")
        author = st.text_input("Author", placeholder="Leo Tolstoy")
        generate_btn = st.button(
            "Generate scene",
            type="primary",
            use_container_width=True,
        )
        error_slot = st.empty()
        analysis_slot = st.empty()

        if generate_btn:
            if image is None:
                request_error = "Choose a page image to continue."
            else:
                st.session_state.generated_result = None
                with st.spinner("Reading the page and composing the scene…"):
                    try:
                        response = requests.post(
                            f"{BACKEND_URL}/process-page/",
                            params={"book_name": book, "author_name": author},
                            files={
                                "file": (
                                    image.name,
                                    image.getvalue(),
                                    image.type or "application/octet-stream",
                                )
                            },
                            timeout=120,
                        )

                        if response.status_code != 200:
                            request_error = (
                                f"Error {response.status_code}: {response.text}"
                            )
                        else:
                            result = response.json()
                            st.session_state.generated_result = result
                    except requests.exceptions.Timeout:
                        request_error = (
                            "The request timed out. Image generation may take longer than expected."
                        )
                    except requests.exceptions.RequestException as error:
                        request_error = f"Could not reach the image service: {error}"
                    except Exception as error:
                        request_error = f"Unable to process this page: {error}"

        if request_error:
            error_slot.error(request_error)

        if result:
            with analysis_slot.container():
                st.markdown('<h2 class="rail-title">Reading notes</h2>', unsafe_allow_html=True)
                st.markdown(result.get("summary", "No summary available"))

                metric_col1, metric_col2 = st.columns(2)
                with metric_col1:
                    confidence = result.get("ocr_confidence", 0)
                    st.metric(
                        "OCR confidence",
                        f"{confidence:.1%}",
                        delta="Good" if confidence > 0.7 else "Low",
                    )
                with metric_col2:
                    evaluation = result.get("evaluation", {})
                    faithfulness = evaluation.get("faithfulness_score", 0)
                    hallucination = evaluation.get("hallucination", False)
                    st.metric(
                        "Faithfulness",
                        f"{faithfulness}/5",
                        delta="Review" if hallucination else "Grounded",
                    )

                with st.expander("Image prompt"):
                    st.code(result.get("image_prompt", ""), language=None)

with canvas_slot.container():
    if result and result.get("image"):
        st.markdown('<p class="canvas-status">GENERATED SCENE</p>', unsafe_allow_html=True)
        st.image(base64.b64decode(result["image"]), use_container_width=True)
    elif image is not None:
        st.markdown('<p class="canvas-status">SOURCE PAGE</p>', unsafe_allow_html=True)
        st.image(image.getvalue(), use_container_width=True)
    else:
        st.markdown(
            '<div class="canvas-empty"><span class="canvas-index">THE CANVAS</span>'
            '<h2>A story,\nreframed.</h2><p>01 — BookVision Studio</p></div>',
            unsafe_allow_html=True,
        )

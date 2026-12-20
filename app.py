import base64
import hashlib
from io import BytesIO
from pathlib import Path

import matplotlib.pyplot as plt
import streamlit as st
from PIL import Image

from src.prediction import predict_digit
from src.preprocessing import preprocess_image
from ui.drawing_canvas import drawing_canvas


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="DigitLab AI",
    page_icon="🔢",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# SESSION STATE
# ============================================================

if "page" not in st.session_state:
    st.session_state.page = "Digit Recognition"

if "theme_choice" not in st.session_state:
    st.session_state.theme_choice = "Dark"

if "result" not in st.session_state:
    st.session_state.result = None

if "result_image_id" not in st.session_state:
    st.session_state.result_image_id = None


# ============================================================
# LOAD EXISTING CSS
# ============================================================

css_path = BASE_DIR / "ui" / "styles.css"

if css_path.exists():
    with open(css_path, encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


# ============================================================
# THEME PALETTES
# ============================================================

DARK = {
    "bg": "#120B1D",
    "sidebar": "#190F27",
    "surface": "#30213F",
    "text": "#F8F4FF",
    "muted": "#C5B3D2",
    "border": "#674B79",
    "button": "#E987A0",
    "button_text": "#211325",
    "active": "#493052",
    "hover": "#493052",
    "track": "#493653",
    "chart_bg": "#30213F",
    "chart_bar": "#9473B2",
    "chart_highlight": "#F18B9C",
    "chart_grid": "#76568E",
}

LIGHT = {
    "bg": "#F5F0F8",
    "sidebar": "#EEE7F3",
    "surface": "#FFFFFF",
    "text": "#241A2E",
    "muted": "#71657B",
    "border": "#D9CBE2",
    "button": "#9A5BB3",
    "button_text": "#FFFFFF",
    "active": "#E5D8EC",
    "hover": "#E9DEF0",
    "track": "#E8DEEE",
    "chart_bg": "#FFFFFF",
    "chart_bar": "#AA88BD",
    "chart_highlight": "#C96D8B",
    "chart_grid": "#D9CBE2",
}


def build_theme_css(palette):
    """Build CSS for the selected color palette."""

    variables = "\n".join(
        f"--dl-{key.replace('_', '-')}: {value};"
        for key, value in palette.items()
    )

    return f"""
    :root {{
        {variables}
        color-scheme: {"dark" if palette == DARK else "light"};
    }}

    html, body,
    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"] {{
        background: {palette["bg"]} !important;
        color: {palette["text"]} !important;
    }}

    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"] > div {{
        background: {palette["sidebar"]} !important;
        color: {palette["text"]} !important;
    }}

    .stApp h1,
    .stApp h2,
    .stApp h3,
    .stApp h4,
    .stApp p,
    .stApp label {{
        color: {palette["text"]};
    }}

    .stApp [data-testid="stCaptionContainer"],
    .stApp [data-testid="stCaptionContainer"] p {{
        color: {palette["muted"]} !important;
    }}

    /* Main content cards */

    .stApp [data-testid="stVerticalBlockBorderWrapper"] {{
        background: {palette["surface"]} !important;
        border-color: {palette["border"]} !important;
        border-radius: 16px !important;
    }}

    /* Metric cards */

    .stApp [data-testid="stMetric"] {{
        background: {palette["surface"]} !important;
        border: 1px solid {palette["border"]} !important;
        border-radius: 14px !important;
        padding: 18px !important;
        box-shadow: none !important;
    }}

    .stApp [data-testid="stMetric"] *,
    .stApp [data-testid="stMetricValue"],
    .stApp [data-testid="stMetricValue"] *,
    .stApp [data-testid="stMetricLabel"],
    .stApp [data-testid="stMetricLabel"] * {{
        color: {palette["text"]} !important;
        -webkit-text-fill-color: {palette["text"]} !important;
    }}

    /* Sidebar branding and status */

    .brand-name,
    .engine-title,
    .engine-status {{
        color: {palette["text"]} !important;
    }}

    .brand-subtitle,
    .sidebar-section-label,
    .engine-detail,
    .sidebar-footer {{
        color: {palette["muted"]} !important;
    }}

    .brand-icon {{
        background: {palette["button"]} !important;
        color: {palette["button_text"]} !important;
    }}

    .engine-card {{
        background: {palette["surface"]} !important;
        border-color: {palette["border"]} !important;
    }}

    .sidebar-footer {{
        border-top-color: {palette["border"]} !important;
    }}

    .status-dot {{
        background: {palette["button"]} !important;
    }}

    /* Navigation buttons */

    section[data-testid="stSidebar"]
    .stButton > button[kind="primary"] {{
        background: {palette["active"]} !important;
        border-color: {palette["border"]} !important;
        color: {palette["text"]} !important;
    }}

    section[data-testid="stSidebar"]
    .stButton > button[kind="secondary"] {{
        background: transparent !important;
        border-color: transparent !important;
        color: {palette["text"]} !important;
    }}

    section[data-testid="stSidebar"]
    .stButton > button:hover {{
        background: {palette["hover"]} !important;
        color: {palette["text"]} !important;
    }}

    /* Main action buttons */

    .stMain .stButton > button[kind="primary"] {{
        background: {palette["button"]} !important;
        color: {palette["button_text"]} !important;
        border-color: {palette["button"]} !important;
    }}

    /* Tabs */

    .stApp [data-testid="stTabs"] button {{
        color: {palette["text"]} !important;
    }}

    .stApp [data-testid="stTabs"] button[aria-selected="true"] {{
        color: {palette["button"]} !important;
    }}

    /* Radio selection */

    .stApp [data-testid="stRadio"] input[type="radio"] {{
        accent-color: {palette["button"]} !important;
    }}

    /* File uploader */

    .stApp [data-testid="stFileUploader"] section {{
        background: {palette["surface"]} !important;
        border-color: {palette["border"]} !important;
    }}

    /* Status and information boxes */

    .stApp [data-testid="stAlert"] {{
        border-radius: 12px !important;
    }}

    /* Custom chart classes */

    .prob-track,
    .model-track {{
        background: {palette["track"]} !important;
    }}

    .prob-fill,
    .model-marker {{
        background: {palette["button"]} !important;
    }}
    """


# ============================================================
# APPLY THEME
# ============================================================

theme_choice = st.session_state.theme_choice

if theme_choice == "Light":
    theme_css = build_theme_css(LIGHT)

elif theme_choice == "Dark":
    theme_css = build_theme_css(DARK)

else:
    # System Default follows browser / operating-system preference.
    theme_css = (
        "@media (prefers-color-scheme: light) {"
        + build_theme_css(LIGHT)
        + "}\n"
        + "@media (prefers-color-scheme: dark) {"
        + build_theme_css(DARK)
        + "}"
    )
#st.markdown(
#   f"<style>{theme_css}</style>",
#   unsafe_allow_html=True
#)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="brand">
            <div class="brand-icon">◈</div>
            <div>
                <div class="brand-name">
                    DigitLab <span>AI</span>
                </div>
                <div class="brand-subtitle">
                    INTELLIGENT VISION STUDIO
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="sidebar-section-label">WORKSPACE</p>',
        unsafe_allow_html=True
    )

    if st.button(
        "▣  Digit Recognition",
        key="nav_recognition",
        type=(
            "primary"
            if st.session_state.page == "Digit Recognition"
            else "secondary"
        ),
        use_container_width=True
    ):
        st.session_state.page = "Digit Recognition"
        st.rerun()

    if st.button(
        "▥  Model Insights",
        key="nav_insights",
        type=(
            "primary"
            if st.session_state.page == "Model Insights"
            else "secondary"
        ),
        use_container_width=True
    ):
        st.session_state.page = "Model Insights"
        st.rerun()

    # ---------- APPEARANCE ----------

    st.markdown(
        '<p class="sidebar-section-label appearance-label">APPEARANCE</p>',
        unsafe_allow_html=True
    )

    st.radio(
        "Theme",
        options=["System Default", "Light", "Dark"],
        key="theme_choice",
        horizontal=True,
        label_visibility="collapsed"
    )

    # ---------- ENGINE STATUS ----------

    st.markdown(
        """
        <div class="engine-card">
            <div class="engine-title">
                Inference Engine
            </div>
            <div class="engine-status">
                <span class="status-dot"></span>
                CNN Model Ready
            </div>
            <div class="engine-detail">
                TensorFlow · Local Inference
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-footer">DigitLab AI · v1.0</div>',
        unsafe_allow_html=True
    )


# ============================================================
# DIGIT RECOGNITION
# ============================================================

if st.session_state.page == "Digit Recognition":

    st.title("Your Handwriting. Decoded by AI.")

    st.write(
        "Draw or upload a handwritten digit "
        "and let the CNN recognize it."
    )

    left, right = st.columns([1, 1], gap="large")

    input_image = None
    image_id = None

    # ---------- INPUT STUDIO ----------

    with left:
        with st.container(border=True):

            st.subheader("Input Studio")
            st.caption("Choose how you want to provide a digit.")

            draw_tab, upload_tab = st.tabs(
                ["✏️ Draw a Digit", "📁 Upload Image"]
            )

            with draw_tab:

                st.caption(
                    "Draw a single digit from 0 to 9, "
                    "then click Use Drawing."
                )

                canvas_result = drawing_canvas()

                if canvas_result.submitted:
                    try:
                        image_data = canvas_result.submitted.split(",", 1)[1]
                        image_bytes = base64.b64decode(image_data)

                        st.session_state["drawn_image_bytes"] = image_bytes

                    except (ValueError, IndexError):
                        st.error("Could not read the drawing.")

            with upload_tab:

                uploaded_file = st.file_uploader(
                    "Upload a handwritten digit",
                    type=["png", "jpg", "jpeg"]
                )

            input_method = st.radio(
                "Select input source",
                ["Drawing Canvas", "Uploaded Image"],
                horizontal=True
            )

            if input_method == "Drawing Canvas":

                drawing_bytes = st.session_state.get(
                    "drawn_image_bytes"
                )

                if drawing_bytes is not None:

                    input_image = Image.open(
                        BytesIO(drawing_bytes)
                    ).convert("RGB")

                    st.image(
                        input_image,
                        caption="Your Drawing",
                        width=180
                    )

                else:
                    st.info(
                        "Draw a digit and click Use Drawing first."
                    )

            else:

                if uploaded_file is not None:
                    try:
                        input_image = Image.open(
                            uploaded_file
                        ).convert("RGB")

                        input_image.load()

                        st.image(
                            input_image,
                            caption="Uploaded Image",
                            width=180
                        )

                    except OSError:
                        st.error("Invalid image file.")

            # ---------- PREDICTION BUTTON ----------

            if input_image is not None:

                image_buffer = BytesIO()
                input_image.save(image_buffer, format="PNG")

                image_id = hashlib.sha256(
                    image_buffer.getvalue()
                ).hexdigest()

                if st.button(
                    "Recognize Digit",
                    type="primary",
                    use_container_width=True
                ):

                    try:
                        digit, confidence, probabilities = predict_digit(
                            input_image
                        )

                        st.session_state.result = {
                            "digit": digit,
                            "confidence": confidence,
                            "probabilities": probabilities
                        }

                        st.session_state.result_image_id = image_id

                    except ValueError as error:

                        st.session_state.result = None
                        st.session_state.result_image_id = None

                        st.error(str(error))

    # ---------- AI RECOGNITION ----------

    with right:
        with st.container(border=True):

            st.subheader("AI Recognition")
            st.caption("Processed image and prediction results")

            if input_image is not None:

                try:
                    _, processed_image = preprocess_image(
                        input_image
                    )

                    st.image(
                        processed_image,
                        caption="Preprocessed Image · 28 × 28",
                        width=180
                    )

                except ValueError as error:
                    st.warning(str(error))

            result = st.session_state.result

            if (
                result is not None
                and image_id is not None
                and st.session_state.result_image_id == image_id
            ):

                st.success(
                    f"Predicted Digit: {result['digit']}"
                )

                st.metric(
                    "Model Confidence",
                    f"{result['confidence'] * 100:.2f}%"
                )

                st.subheader("Prediction Probabilities")

                chart_data = {
                    str(i): float(result["probabilities"][i]) * 100
                    for i in range(10)
                }

                st.bar_chart(
                    chart_data,
                    y_label="Probability (%)"
                )

            else:
                st.info("Ready to recognize your digit.")

    # ---------- HOW IT WORKS ----------

    st.write("")

    with st.container(border=True):

        st.subheader("How It Works")

        st.write(
            "Image Input → Grayscale → Background Correction "
            "→ Crop & Center → Normalize → CNN Prediction"
        )


# ============================================================
# MODEL INSIGHTS
# ============================================================

elif st.session_state.page == "Model Insights":

    st.title("Model Insights")

    st.write(
        "Performance of the models evaluated during development."
    )

    # ---------- METRICS ----------

    col1, col2, col3 = st.columns(3)

    col1.metric("CNN Test Accuracy", "98.72%")
    col2.metric("Input Resolution", "28 × 28")
    col3.metric("Output Classes", "10")

    st.subheader("Model Performance Comparison")

    model_scores = {
        "Logistic Regression": 92.62,
        "Random Forest": 97.04,
        "SVM": 97.67,
        "MLP": 97.25,
        "CNN": 98.72
    }

    names = list(model_scores.keys())
    scores = list(model_scores.values())

    # ---------- GRAPH THEME ----------

    # Matplotlib runs in Python, so it cannot directly read
    # the browser's system color preference.
    # System Default uses the dark graph palette.

    graph_theme = (
        LIGHT
        if st.session_state.theme_choice == "Light"
        else DARK
    )

    background = graph_theme["chart_bg"]
    text_color = graph_theme["text"]
    muted_color = graph_theme["muted"]

    colors = [
        graph_theme["chart_bar"],
        graph_theme["chart_bar"],
        graph_theme["chart_bar"],
        graph_theme["chart_bar"],
        graph_theme["chart_highlight"]
    ]

    # ---------- MODEL COMPARISON GRAPH ----------

    fig, ax = plt.subplots(figsize=(10, 4.5))

    bars = ax.barh(
        names,
        scores,
        color=colors,
        height=0.55
    )

    ax.set_xlim(90, 100.4)
    ax.set_xticks([90, 92, 94, 96, 98, 100])

    ax.set_xlabel(
        "Test Accuracy (%)",
        color=muted_color,
        fontsize=11
    )

    ax.set_title(
        "Model Accuracy Comparison",
        loc="left",
        fontsize=15,
        fontweight="bold",
        color=text_color,
        pad=22
    )

    ax.invert_yaxis()

    ax.grid(
        axis="x",
        color=graph_theme["chart_grid"],
        linestyle="--",
        linewidth=0.7,
        alpha=0.45
    )

    ax.set_axisbelow(True)

    for bar, score in zip(bars, scores):

        ax.text(
            score + 0.12,
            bar.get_y() + bar.get_height() / 2,
            f"{score:.2f}%",
            va="center",
            fontsize=10,
            fontweight="bold",
            color=text_color
        )

    for spine in ax.spines.values():
        spine.set_visible(False)

    fig.patch.set_facecolor(background)
    ax.set_facecolor(background)

    ax.tick_params(
        axis="both",
        length=0,
        colors=muted_color,
        labelsize=10
    )

    fig.tight_layout(pad=2)

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)

    st.caption(
        "SVM was trained on 20,000 samples. "
        "Training configurations differ, so this "
        "is not a fully controlled benchmark."
    )

    # ---------- CNN ARCHITECTURE ----------

    with st.container(border=True):

        st.subheader("CNN Architecture")

        st.write(
            "Input (28×28×1) → Conv2D (32) → MaxPooling "
            "→ Conv2D (64) → MaxPooling → Flatten "
            "→ Dense (64) → Softmax (10)"
        )
"""Weeks 2 and 3: image and short-video deepfake detector web app.

Run from the project root:
    streamlit run app.py
"""
import sys
import tempfile
from pathlib import Path

import cv2
import streamlit as st

sys.path.insert(0, str(Path(__file__).parent / "src"))     # lets us import our own files from src/

st.set_page_config(page_title="Deepfake Detector", layout="wide")
st.title("Deepfake Detector")
st.write("Upload a photo or a short video. Every face in it is checked separately.")
VIDEO_TYPES = ["mp4", "mov", "avi", "webm", "mkv"]
upload = st.file_uploader("Choose a photo or video", type=["jpg", "jpeg", "png", "webp", "bmp", *VIDEO_TYPES])

# PyTorch and Transformers take a while to import the first time, so we import them
# only after the page is drawn. Python remembers imports, so later clicks are instant.
with st.spinner("Starting up (only slow the first time)..."):
    from detector import CROP_MARGIN, MIN_FACE, analyse_image, load_classifier, load_video_classifier, read_image
    from face_pipeline import load_detector
    from video import FRAMES, analyse_video


@st.cache_resource(show_spinner="Loading the models (only the first time)...")
def load_models():
    """Load the models once. Streamlit reruns this file on every click, so we cache them."""
    classifier = load_classifier()
    return load_detector(), classifier, load_video_classifier(classifier)


def to_rgb(image_bgr):
    return cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)


face_detector, classifier, video_classifier = load_models()

# ---------- Sidebar: what is behind the app ----------

with st.sidebar:
    st.header("How it works")
    st.markdown(
        "1. MediaPipe BlazeFace finds every face.\n"
        f"2. Each face is cut out as a square, {1 + CROP_MARGIN:.1f} times the size of the face box.\n"
        f"3. **{classifier.name}**, a Vision Transformer, gives a Real and a Fake score.\n"
        f"4. A Fake score of {classifier.not_sure[1]:.0%} or more means AI-Manipulated, "
        f"and below {classifier.not_sure[0]:.0%} means Real.\n"
        f"5. Scores in between, and faces smaller than {MIN_FACE} pixels, are marked Not sure.\n"
        f"6. For a video, up to {FRAMES} frames are checked by **{video_classifier.name}** and their scores are averaged. "
        f"{video_classifier.not_sure[1]:.0%} or more means AI-Manipulated, below {video_classifier.not_sure[0]:.0%} means Real."
    )
    st.warning(
        "The model can be wrong, especially on webcam pictures, mouth-only fakes and new kinds of fakes. "
        "Treat the result as a hint, not proof."
    )

# ---------- Main page ----------

def show_video(upload):
    """Analyse an uploaded video and draw its results."""
    # OpenCV can only read videos from disk, so we save the upload for a moment.
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / f"video{Path(upload.name).suffix}"
        path.write_bytes(upload.getvalue())
        try:
            with st.spinner("Checking the video frame by frame..."):
                result = analyse_video(path, face_detector, video_classifier)
        except ValueError as error:
            st.error(f"{error} Please upload an MP4, MOV, AVI, WEBM or MKV video.")
            return

    left, right = st.columns(2)
    left.subheader("Uploaded video")
    left.video(upload)
    right.subheader("Result")
    show = {"Real": right.success, "AI-Manipulated": right.error, "Not sure": right.warning}[result["label"]]
    show(f"**{result['label']}**  \n{result['reason']}")
    if result["fake"] is not None:
        right.progress(result["fake"], text=f"Average Fake score: {result['fake']:.1%}")
    right.write(f"A clear face was found in {result['used']} of {len(result['frames'])} checked frames.")

    usable = [frame for frame in result["frames"] if frame["fake"] is not None]
    if not usable:
        return
    st.subheader("Fake score over time")
    st.line_chart({"Seconds": [frame["seconds"] for frame in usable],
                   "Fake score (%)": [100 * frame["fake"] for frame in usable]},
                  x="Seconds", y="Fake score (%)")
    st.subheader("Most suspicious frames")
    worst = sorted(usable, key=lambda frame: frame["fake"], reverse=True)[:3]
    for column, frame in zip(st.columns(3), worst):
        column.image(to_rgb(frame["boxed"]), caption=f"{frame['seconds']:.1f} s, Fake {frame['fake']:.1%}")


if upload is None:
    st.stop()                                     # nothing to do until a file arrives

if Path(upload.name).suffix.lower().lstrip(".") in VIDEO_TYPES:
    show_video(upload)
    st.stop()

try:
    image = read_image(upload)
except ValueError:
    st.error("This file could not be opened as an image. Please upload a JPG, PNG, WEBP or BMP photo.")
    st.stop()

with st.spinner("Looking for faces..."):
    result = analyse_image(image, face_detector, classifier)
faces = result["faces"]

left, right = st.columns(2)
left.subheader("Uploaded image")
left.image(to_rgb(image))
right.subheader(f"Faces found: {len(faces)}")
right.image(to_rgb(result["boxed"]))

if not faces:
    st.warning(
        "No face was found, so there is nothing to check. "
        "Try a photo where the face is larger, well lit and facing the camera."
    )
    st.stop()

labels = [face["label"] for face in faces]
st.subheader("Results")
st.write(f"{labels.count('Real')} face(s) look real, {labels.count('AI-Manipulated')} look "
         f"AI-manipulated, {labels.count('Not sure')} not sure.")

per_row = 3
for start in range(0, len(faces), per_row):
    columns = st.columns(per_row)
    for number, (column, face) in enumerate(zip(columns, faces[start:start + per_row]), start + 1):
        with column.container(border=True):
            st.image(face["crop"], caption=f"Face {number}")
            text = f"**{face['label']}**  \n{face['confidence']:.1%} confident"   # two spaces + \n = new line
            if face["label"] == "Real":
                st.success(text)
            elif face["label"] == "Not sure":
                st.warning(f"**Not sure**  \n{face['reason']}")
            else:
                st.error(text)
            st.progress(face["real"], text=f"Real: {face['real']:.1%}")
            st.progress(face["fake"], text=f"Fake: {face['fake']:.1%}")

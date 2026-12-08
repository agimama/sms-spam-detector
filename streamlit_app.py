from pathlib import Path

import joblib
import streamlit as st


@st.cache_resource
def load_model():
    return joblib.load(Path(__file__).with_name("sms_spam_model.joblib"))


st.set_page_config(page_title="SMS Spam Detector")
st.title("SMS Spam Detector")

with st.form("message_form"):
    message = st.text_area("Text message", placeholder="Type or paste a message")
    submitted = st.form_submit_button("Check message", type="primary")

if submitted:
    if not message.strip():
        st.warning("Type or paste a message first.")
    else:
        model = load_model()
        features = model[:-1].transform([message])
        if features.nnz == 0:
            st.warning("I can’t tell from this message. Try another one with words or numbers.")
        else:
            classifier = model[-1]
            predicted_class = classifier.predict(features)[0]
            class_index = model.classes_.tolist().index(predicted_class)
            confidence = classifier.predict_proba(features)[0, class_index]
            if predicted_class == "spam":
                st.warning(f"Spam · {confidence:.1%} confidence")
            else:
                st.success(f"Not spam · {confidence:.1%} confidence")

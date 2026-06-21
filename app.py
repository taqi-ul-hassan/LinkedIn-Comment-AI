import streamlit as st

st.set_page_config(
    page_title="LinkedIn Comment AI",
    page_icon="💬",
    layout="wide"
)

st.title("💬 LinkedIn Comment AI")
st.subheader("Generate meaningful LinkedIn comments in seconds")

# User Background
user_background = st.text_input(
    "About You",
    placeholder="Computer Science Student, Python Tutor, Data Analyst"
)

# Post Content
post_content = st.text_area(
    "Paste LinkedIn Post",
    height=250,
    placeholder="Paste LinkedIn post content here..."
)

col1, col2 = st.columns(2)

with col1:
    tone = st.selectbox(
        "Tone",
        [
            "Professional",
            "Thoughtful",
            "Friendly",
            "Expert"
        ]
    )

with col2:
    length = st.selectbox(
        "Length",
        [
            "Short",
            "Medium",
            "Long"
        ]
    )

generate = st.button(
    "Generate Comments",
    use_container_width=True
)

st.divider()

if generate:
    st.subheader("Generated Comments")

for i in range(1, 6):
    st.text_area(
        f"Comment {i}",
        value="Generated comment will appear here...",
        height=100
    )
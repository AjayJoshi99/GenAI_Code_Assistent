import streamlit as st
import requests
import re


API_BASE_URL = "http://localhost:8000/rag"

st.set_page_config(
    page_title="GenAI Code Assistant",
    page_icon="🚀",
    layout="wide"
)


def render_markdown_sections(markdown_text: str):

    sections = re.split(
        r"(?=^## )",
        markdown_text,
        flags=re.MULTILINE
    )

    if sections:

        first = sections[0].strip()

        if first and not first.startswith("##"):
            st.markdown(first)

    for section in sections[1:]:

        lines = section.split("\n")

        title = lines[0].replace("##", "").strip()

        content = "\n".join(lines[1:]).strip()

        with st.expander(
            title,
            expanded=False
        ):
            st.markdown(content)

def extract_content(data):

    if isinstance(data, str):
        return data

    if isinstance(data, dict):

        if "llm_response" in data:
            return data["llm_response"]

        if "content" in data:
            return data["content"]

    return str(data)



st.title("🚀 GenAI Code Assistant")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Feature",
    [
        "Upload Repository",
        "Repository Summary",
        "Code Review",
        "Generate README"
    ]
)



if page == "Upload Repository":

    st.header("📦 Upload Repository")

    uploaded_file = st.file_uploader(
        "Upload ZIP Repository",
        type=["zip"]
    )

    if st.button("Upload"):

        if uploaded_file is None:
            st.warning("Please upload a zip file")
            st.stop()

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file,
                "application/zip"
            )
        }

        with st.spinner("Uploading repository..."):

            response = requests.post(
                f"{API_BASE_URL}/upload",
                files=files
            )

        if response.status_code == 200:

            result = response.json()

            st.success("Repository uploaded successfully")

            st.json(result)

        else:

            st.error(response.text)


elif page == "Repository Summary":

    st.header("📖 Repository Summary")

    repo_id = st.text_input(
        "Repository ID"
    )

    user_id = st.text_input(
        "User ID"
    )

    if st.button("Generate Summary"):

        if not repo_id:

            st.warning("Enter repo_id")
            st.stop()

        with st.spinner("Generating summary..."):

            response = requests.get(
                f"{API_BASE_URL}/summary",
                params={
                    "repo_id": repo_id,
                    "user_id": user_id
                }
            )

        if response.status_code == 200:

            data = response.json()

            col1, col2 = st.columns(2)

           
            st.divider()

            summary = extract_content(
                data.get("summary")
            )

            st.subheader("📖 Repository Summary")

            render_markdown_sections(summary)

        else:

            st.error(response.text)


elif page == "Code Review":

    st.header("🔍 Code Review")

    repo_id = st.text_input(
        "Repository ID"
    )

    query = st.text_area(
        "Review Query",
        height=150,
        placeholder="""
Examples:

Review authentication flow

Find performance bottlenecks

Find security issues

Suggest code improvements
"""
    )

    if st.button("Run Review"):

        if not repo_id:
            st.warning("Enter repo_id")
            st.stop()

        if not query:
            st.warning("Enter review query")
            st.stop()

        payload = {
            "repo_id": repo_id,
            "query": query
        }

        with st.spinner(
            "Analyzing repository..."
        ):

            response = requests.post(
                f"{API_BASE_URL}/review",
                json=payload
            )

        if response.status_code == 200:

            data = response.json()

            review = extract_content(
                data.get("suggestions")
            )

            st.divider()

            st.subheader(
                "📝 Review Report"
            )

            st.markdown(review)

        else:

            st.error(response.text)


elif page == "Generate README":

    st.header("📝 README Generator")

    repo_id = st.text_input(
        "Repository ID"
    )

    if st.button("Generate README"):

        if not repo_id:
            st.warning("Enter repo_id")
            st.stop()

        payload = {
            "repo_id": repo_id
        }

        with st.spinner(
            "Generating README..."
        ):

            response = requests.post(
                f"{API_BASE_URL}/generate",
                json=payload
            )

        if response.status_code == 200:

            data = response.json()

            markdown_content = data.get(
                "markdown",
                ""
            )

            st.divider()

            st.subheader(
                "📄 README Preview"
            )

            st.markdown(
                markdown_content
            )

            st.download_button(
                label="⬇ Download README.md",
                data=markdown_content,
                file_name="README.md",
                mime="text/markdown"
            )

        else:

            st.error(response.text)


st.sidebar.markdown("---")
st.sidebar.info(
    """
GenAI Code Assistant

Features:
- Repository Upload
- Summary Generation
- Code Review
- README Generation
"""
)
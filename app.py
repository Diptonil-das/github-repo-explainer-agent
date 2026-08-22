import streamlit as st

from agent import explain_repository


st.set_page_config(
    page_title="GitHub Repository Explainer Agent",
    page_icon="🔍",
    layout="wide",
)

st.title("GitHub Repository Explainer Agent")
st.write(
    "Explain the purpose, structure, technology stack, and improvement "
    "opportunities of a repository stored on your computer."
)

st.info(
    "The scanner reads a limited preview of supported text files, ignores common "
    "secret and build files, and does not execute repository code. The Qwen model "
    "runs locally through Ollama."
)

repo_path = st.text_input(
    "Local repository path",
    placeholder="/Users/your-name/projects/example-repository",
    help="Clone a GitHub repository locally, then enter its folder path here.",
)

if st.button("Explain Repository", type="primary"):
    if not repo_path.strip():
        st.warning("Enter a local repository path before continuing.")
    else:
        try:
            with st.spinner("Scanning and explaining the repository..."):
                explanation = explain_repository(repo_path.strip())

            st.subheader("Repository Explanation")
            st.markdown(explanation)
        except Exception as error:
            st.error(
                "The repository could not be analyzed. Confirm that the path is "
                "correct and that Ollama is running with the qwen3:8b model."
            )
            st.caption(f"Technical details: {error}")

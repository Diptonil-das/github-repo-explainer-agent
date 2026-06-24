import streamlit as st
from agent import agent

st.set_page_config(
    page_title="GitHub Repository Explainer Agent",
    layout="wide"
)

st.title("GitHub Repository Explainer Agent")
st.write(
    "A local LangChain ReAct agent that scans a repository folder and explains its structure, purpose, tech stack, and improvements."
)

repo_path = st.text_input(
    "Enter local repository path:",
    value="~/langchain-projects/coding-assistant-agent"
)

if st.button("Explain Repository"):
    if not repo_path.strip():
        st.warning("Please enter a repository path.")
    else:
        with st.spinner("Agent is scanning and explaining the repository..."):
            response = agent.invoke({
                "messages": [
                    {
                        "role": "user",
                        "content": f"Explain this repository in detail: {repo_path}"
                    }
                ]
            })

        st.subheader("Repository Explanation")
        st.write(response["messages"][-1].content)

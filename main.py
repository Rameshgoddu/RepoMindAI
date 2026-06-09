import streamlit as st
import requests
import base64

st.title("🚀 RepoMind AI")

repo_url = st.text_input("Enter GitHub Repository URL")

if repo_url:

    parts = repo_url.strip().split("/")

    if len(parts) >= 5:

        owner = parts[3]
        repo = parts[4]

        if st.button("Analyze"):

            repo_api = f"https://api.github.com/repos/{owner}/{repo}"

            response = requests.get(repo_api)

            if response.status_code == 200:

                data = response.json()

                st.session_state["data"] = data
                st.session_state["owner"] = owner
                st.session_state["repo"] = repo

                contents_url = f"https://api.github.com/repos/{owner}/{repo}/contents"

                contents_response = requests.get(contents_url)

                if contents_response.status_code == 200:
                    st.session_state["contents"] = contents_response.json()

# -----------------------
# SHOW DATA
# -----------------------

if "data" in st.session_state:

    data = st.session_state["data"]
    contents = st.session_state["contents"]

    file_names = [item["name"] for item in contents]

    st.subheader("Repository Details")

    st.write("Description:", data.get("description"))
    st.write("Language:", data.get("language"))
    st.write("Stars:", data.get("stargazers_count"))

    st.subheader("Repository Structure")

    for item in contents:

        if item["type"] == "dir":
            st.write("📁", item["name"])

        elif item["type"] == "file":
            st.write("📄", item["name"])

    st.subheader("Important Files")

    important_files = [
        "README.md",
        "requirements.txt",
        "setup.py",
        "pyproject.toml",
        "package.json"
    ]

    for item in contents:

        if item["name"] in important_files:
            st.write("⭐", item["name"])

    st.subheader("Tech Stack")

    if "requirements.txt" in file_names:
        st.write("🐍 Python")

    if "pyproject.toml" in file_names:
        st.write("⚙️ Python Project")

    if "package.json" in file_names:
        st.write("🟨 Node.js")

    st.subheader("🤖 AI Repository Assistant")

    question = st.text_input(
        "Ask something about the repository"
    )

    if question:

        q = question.lower()

        if "project" in q:

            st.write(
                data.get(
                    "description",
                    "No description available"
                )
            )

        elif "important" in q:

            st.write("Important Files:")

            for item in contents:

                if item["name"] in important_files:
                    st.write("⭐", item["name"])

        elif "tech" in q:

            st.write("Detected Technologies:")

            if "requirements.txt" in file_names:
                st.write("🐍 Python")

            if "pyproject.toml" in file_names:
                st.write("⚙️ Python Project")

            if "package.json" in file_names:
                st.write("🟨 Node.js")

        else:

            st.write(
                "I don't know yet. More AI features coming soon."
            )
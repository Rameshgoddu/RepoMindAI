import streamlit as st
import requests
import base64

st.set_page_config(page_title="RepoMind AI")

st.title("🚀 RepoMind AI")

# Session State

if "data" not in st.session_state:
    st.session_state["data"] = None

if "contents" not in st.session_state:
    st.session_state["contents"] = []

if "readme" not in st.session_state:
    st.session_state["readme"] = ""

# Input

repo_url = st.text_input(
    "Enter GitHub Repository URL",
    key="repo_url"
)

# Analyze Repository

if st.button("Analyze"):

    parts = repo_url.strip().split("/")

    if len(parts) >= 5:

        owner = parts[3]
        repo = parts[4]

        repo_api = f"https://api.github.com/repos/{owner}/{repo}"

        response = requests.get(repo_api)

        if response.status_code == 200:

            data = response.json()

            st.session_state["data"] = data

            # Repository Contents

            contents_url = (
                f"https://api.github.com/repos/{owner}/{repo}/contents"
            )

            contents_response = requests.get(contents_url)

            if contents_response.status_code == 200:

                st.session_state["contents"] = (
                    contents_response.json()
                )

            # README

            readme_url = (
                f"https://api.github.com/repos/{owner}/{repo}/readme"
            )

            readme_response = requests.get(readme_url)

            if readme_response.status_code == 200:

                readme_data = readme_response.json()

                readme_content = base64.b64decode(
                    readme_data["content"]
                ).decode(
                    "utf-8",
                    errors="ignore"
                )

                st.session_state["readme"] = readme_content

        else:

            st.error("Invalid Repository URL")

# Show Repository Data

if st.session_state["data"]:

    data = st.session_state["data"]
    contents = st.session_state["contents"]
    readme = st.session_state["readme"]

    file_names = [
        item["name"]
        for item in contents
    ]

    # Repository Details

    st.subheader("📋 Repository Details")

    st.write(
        "Description:",
        data.get("description", "No description")
    )

    st.write(
        "Language:",
        data.get("language", "Unknown")
    )

    st.write(
        "Stars:",
        data.get("stargazers_count", 0)
    )

    # README Preview

    if readme:

        st.subheader("📖 README Preview")

        st.text(readme[:1000])

    # Health Score

    score = 0

    if data.get("description"):
        score += 30

    if data.get("language"):
        score += 30

    if data.get("stargazers_count", 0) > 100:
        score += 40

    st.subheader("⭐ Health Score")

    st.write(f"{score}/100")

    # Repository Structure

    st.subheader("📂 Repository Structure")

    for item in contents:

        if item["type"] == "dir":
            st.write("📁", item["name"])

        else:
            st.write("📄", item["name"])

    # Important Files

    st.subheader("⭐ Important Files")

    important_files = [
        "README.md",
        "requirements.txt",
        "setup.py",
        "pyproject.toml",
        "package.json",
        "Dockerfile"
    ]

    for item in contents:

        if item["name"] in important_files:

            st.write(
                "⭐",
                item["name"]
            )

    # Tech Stack

    st.subheader("🛠️ Tech Stack")

    if "requirements.txt" in file_names:
        st.write("🐍 Python")

    if "pyproject.toml" in file_names:
        st.write("⚙️ Python Project")

    if "package.json" in file_names:
        st.write("🟨 Node.js")

    if "Dockerfile" in file_names:
        st.write("🐳 Docker")

    # Architecture

    st.subheader("🏗️ Architecture")

    if (
        "requirements.txt" in file_names
        or "pyproject.toml" in file_names
    ):

        st.write("👤 User")
        st.write("⬇️")
        st.write("⚙️ Python Application")
        st.write("⬇️")
        st.write("🗄️ Database / Storage")

    elif "package.json" in file_names:

        st.write("👤 User")
        st.write("⬇️")
        st.write("🌐 Frontend")
        st.write("⬇️")
        st.write("⚙️ Backend")
        st.write("⬇️")
        st.write("🗄️ Database")

    else:

        st.write("Basic Project Structure Detected")

    # Documentation Score

    st.subheader("📚 Documentation Score")

    doc_score = 0

    if "README.md" in file_names:
        doc_score += 50

    if data.get("description"):
        doc_score += 25

    if len(file_names) > 5:
        doc_score += 25

    st.write(f"{doc_score}/100")

    # Contribution Advisor

    st.subheader("🤝 Contribution Advisor")

    difficulty = "Beginner"

    if len(file_names) > 50:
        difficulty = "Advanced"

    elif len(file_names) > 20:
        difficulty = "Intermediate"

    st.write("Difficulty Level:", difficulty)

    st.write("Recommended Starting Files:")

    for item in contents:

        if item["name"] in [
            "README.md",
            "docs",
            "tests"
        ]:

            st.write("⭐", item["name"])

    # AI Repository Assistant

    st.subheader("🤖 AI Repository Assistant")

    question = st.text_input(
        "Ask something about the repository",
        key="repo_question"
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

            if "Dockerfile" in file_names:
                st.write("🐳 Docker")

        else:

            st.write("I don't know yet.")
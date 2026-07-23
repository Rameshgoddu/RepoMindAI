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
if "contributors" not in st.session_state:
    st.session_state["contributors"] = []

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

            contents_url = f"https://api.github.com/repos/{owner}/{repo}/contents"
            contents_response = requests.get(contents_url)
            if contents_response.status_code == 200:
                st.session_state["contents"] = contents_response.json()
            else:
                st.session_state["contents"] = []

            readme_url = f"https://api.github.com/repos/{owner}/{repo}/readme"
            readme_response = requests.get(readme_url)
            if readme_response.status_code == 200:
                readme_data = readme_response.json()
                readme_content = base64.b64decode(
                    readme_data.get("content", "")
                ).decode("utf-8", errors="ignore")
                st.session_state["readme"] = readme_content
            else:
                st.session_state["readme"] = ""

            contributors_url = f"https://api.github.com/repos/{owner}/{repo}/contributors"
            contributors_response = requests.get(contributors_url)
            if contributors_response.status_code == 200:
                st.session_state["contributors"] = contributors_response.json()
            else:
                st.session_state["contributors"] = []
        else:
            st.error("Invalid Repository URL")
            st.session_state["data"] = None
            st.session_state["contents"] = []
            st.session_state["readme"] = ""
            st.session_state["contributors"] = []
    else:
        st.error("Please enter a full GitHub repository URL like https://github.com/owner/repo")

# Show Repository Data
if st.session_state["data"]:
    data = st.session_state["data"]
    contents = st.session_state["contents"]
    readme = st.session_state["readme"]
    contributors = st.session_state["contributors"]
    file_names = [item["name"] for item in contents]

    # Repository Details
    st.subheader("📋 Repository Details")
    st.write("Description:", data.get("description", "No description"))
    st.write("Language:", data.get("language", "Unknown"))
    st.write("Stars:", data.get("stargazers_count", 0))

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
        if item.get("type") == "dir":
            st.write("📁", item.get("name"))
        else:
            st.write("📄", item.get("name"))

    # Important Files
    st.subheader("⭐ Important Files")
    important_files = [
        "README.md",
        "requirements.txt",
        "setup.py",
        "pyproject.toml",
        "package.json",
        "Dockerfile",
    ]
    for item in contents:
        if item.get("name") in important_files:
            st.write("⭐", item.get("name"))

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
    if "requirements.txt" in file_names or "pyproject.toml" in file_names:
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

    # Top Contributors
    st.subheader("👥 Top Contributors")
    if contributors:
        for contributor in contributors[:5]:
            st.write(
                contributor.get("login", "Unknown"),
                "-",
                contributor.get("contributions", 0),
                "contributions",
            )
    else:
        st.write("No contributors found or repository is empty.")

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
        if item.get("name") in ["README.md", "docs", "tests"]:
            st.write("⭐", item.get("name"))

    # AI Repository Assistant
    st.subheader("🤖 AI Repository Assistant")
    question = st.text_input("Ask something about the repository", key="repo_question")
    if question:
        q = question.lower()
        if "project" in q:
            st.write(data.get("description", "No description available"))
        elif "important" in q:
            st.write("Important Files:")
            for item in contents:
                if item.get("name") in important_files:
                    st.write("⭐", item.get("name"))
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

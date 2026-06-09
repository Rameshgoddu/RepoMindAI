import streamlit as st
import requests
import base64

st.title("🚀 RepoMind AI")

repo_url = st.text_input("Enter GitHub Repository URL")

if st.button("Analyze"):

    parts = repo_url.strip().split("/")

    if len(parts) >= 5:

        owner = parts[3]
        repo = parts[4]

        st.success("Repository Found!")

        # Repository Info
        repo_api = f"https://api.github.com/repos/{owner}/{repo}"

        response = requests.get(repo_api)

        if response.status_code == 200:

            data = response.json()

            st.subheader("Repository Details")

            st.write("Owner:", owner)
            st.write("Repository:", repo)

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

            # Health Score
            score = 0

            if data.get("description"):
                score += 30

            if data.get("language"):
                score += 30

            if data.get("stargazers_count", 0) > 100:
                score += 40

            st.subheader("Health Score")

            st.write(f"⭐ {score}/100")

            # Popularity
            st.subheader("Popularity")

            stars = data.get("stargazers_count", 0)

            if stars > 10000:
                st.success("🔥 Highly Popular Repository")

            elif stars > 1000:
                st.info("⭐ Popular Repository")

            else:
                st.warning("🌱 Growing Repository")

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

                st.subheader("README Preview")

                st.text(readme_content[:1000])

                st.subheader("AI Summary")

                summary = readme_content[:300]

                st.write(summary)

            # Repository Structure
            st.subheader("Repository Structure")

            contents_url = (
                f"https://api.github.com/repos/{owner}/{repo}/contents"
            )

            contents_response = requests.get(contents_url)

            if contents_response.status_code == 200:

                contents = contents_response.json()

                file_names = []

                for item in contents:

                    file_names.append(item["name"])

                    if item["type"] == "dir":
                        st.write("📁", item["name"])

                    elif item["type"] == "file":
                        st.write("📄", item["name"])

                # Important Files
                st.subheader("Important Files")

                important_files = [
                    "README.md",
                    "requirements.txt",
                    "package.json",
                    "setup.py",
                    "pyproject.toml",
                    "Dockerfile"
                ]

                for item in contents:

                    if item["name"] in important_files:

                        st.write(
                            "⭐",
                            item["name"]
                        )

                # Tech Stack
                st.subheader("Tech Stack")

                if "requirements.txt" in file_names:
                    st.write("🐍 Python")

                if "pyproject.toml" in file_names:
                    st.write("⚙️ Python Project")

                if "package.json" in file_names:
                    st.write("🟨 Node.js")

                if "pom.xml" in file_names:
                    st.write("☕ Java")

                if "Cargo.toml" in file_names:
                    st.write("🦀 Rust")

                if "Dockerfile" in file_names:
                    st.write("🐳 Docker")

                # Architecture
                st.subheader("Architecture")

                if (
                    "requirements.txt" in file_names
                    or "pyproject.toml" in file_names
                ):

                    st.write("👤 User")
                    st.write("⬇️")
                    st.write("⚙️ Python Backend")
                    st.write("⬇️")
                    st.write("🗄️ Database")

                elif "package.json" in file_names:

                    st.write("👤 User")
                    st.write("⬇️")
                    st.write("🌐 Frontend")
                    st.write("⬇️")
                    st.write("⚙️ Backend")

                else:

                    st.write(
                        "Basic Project Structure Detected"
                    )

                # Documentation Score
                st.subheader("Documentation Score")

                doc_score = 0

                if "README.md" in file_names:
                    doc_score += 50

                if data.get("description"):
                    doc_score += 25

                if len(file_names) > 5:
                    doc_score += 25

                st.write(
                    f"📚 Documentation Score: {doc_score}/100"
                )

                # Contribution Advisor
                st.subheader("Contribution Advisor")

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

st.subheader("AI Repository Assistant")

question = st.text_input(
    "Ask something about the repository"
)

if question:

    q = question.lower()

    if "what does this project do" in q:
        st.write(
            data.get(
                "description",
                "No description available"
            )
        )

    elif "important files" in q:
        st.write(
            "Important files are:"
        )

        for item in contents:

            if item["name"] in [
                "README.md",
                "requirements.txt",
                "setup.py",
                "pyproject.toml"
            ]:

                st.write("⭐", item["name"])

    elif "tech stack" in q:

        st.write("Detected Technologies:")

        if "requirements.txt" in file_names:
            st.write("🐍 Python")

        if "package.json" in file_names:
            st.write("🟨 Node.js")

        if "Dockerfile" in file_names:
            st.write("🐳 Docker")

    else:
        st.write(
            "Sorry, I don't know yet. "
            "More AI features coming soon."
        )

else:
    st.error("Repository not found")
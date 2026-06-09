import streamlit as st
import requests

st.title("RepoMind AI")

repo_url = st.text_input("Enter GitHub Repository URL")

if st.button("Analyze"):

    parts = repo_url.split("/")

    if len(parts) >= 5:

        owner = parts[3]
        repo = parts[4]

        st.success("Repository Found!")

        st.write("Owner:", owner)
        st.write("Repository:", repo)

        url = f"https://api.github.com/repos/{owner}/{repo}"

        response = requests.get(url)
        data = response.json()

        st.write("Description:", data.get("description", "No description"))
        st.write("Language:", data.get("language", "Unknown"))
        st.write("Stars:", data.get("stargazers_count", 0))

        # Health Score
        score = 0

        if data.get("description"):
            score += 30

        if data.get("language"):
            score += 30

        if data.get("stargazers_count", 0) > 100:
            score += 40

        st.write("Health Score:", score, "/100")

        # Popularity
        if data.get("stargazers_count", 0) > 10000:
            st.success("🔥 Highly Popular Repository")
        elif data.get("stargazers_count", 0) > 1000:
            st.info("⭐ Popular Repository")
        else:
            st.warning("🌱 Growing Repository")

    else:
        st.error("Invalid GitHub URL")
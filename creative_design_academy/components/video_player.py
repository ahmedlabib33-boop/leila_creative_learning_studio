import streamlit as st


def render_video_resources(videos):
    for title, url in videos:
        st.markdown(
            f"""
            <div class="academy-card-light">
              <h4>{title}</h4>
              <p>Open the current tutorial or playlist search from YouTube or official learning channels.</p>
              <a href="{url}" target="_blank">Open video resource</a>
            </div>
            """,
            unsafe_allow_html=True,
        )


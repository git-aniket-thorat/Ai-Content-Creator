import json
import os
from typing import Optional

import streamlit as st

from agent import ContentCreationAgent, ScriptTone, ThumbnailStyle

st.set_page_config(page_title="Content Creation Agent", layout="centered")


def get_enum_values(enum_cls):
    return [e.value for e in enum_cls]


def main():
    st.title("AI Content Creation — Short Video Assistant")

    st.sidebar.header("Generation Settings")
    topic = st.sidebar.text_input("Video Topic / Title", value="Quick Python Tutorial")

    tone = st.sidebar.selectbox("Script Tone", options=get_enum_values(ScriptTone), index=3)
    thumb_style = st.sidebar.selectbox("Thumbnail Style", options=get_enum_values(ThumbnailStyle), index=2)
    timezone = st.sidebar.text_input("Timezone (IANA)", value=os.getenv("USER_TIMEZONE", "UTC"))

    save_to_file = st.sidebar.checkbox("Save output to file", value=True)

    if st.sidebar.button("Generate Content"):
        if not topic.strip():
            st.sidebar.error("Please provide a non-empty topic.")
            return

        agent = ContentCreationAgent(
            script_tone=ScriptTone(tone),
            thumbnail_style=ThumbnailStyle(thumb_style),
            timezone=timezone,
        )

        with st.spinner("Generating script, thumbnail and schedule..."):
            try:
                result = agent.generate_content(
                    video_topic=topic,
                    target_audience_timezone=timezone,
                    style_tone=tone,
                    thumbnail_style=thumb_style,
                    save_to_file=save_to_file,
                    output_file="streamlit_generated_content.json",
                )
            except Exception as e:
                st.error(f"Generation failed: {e}")
                return

        st.success("Content generated")

        st.header("Script")
        st.text_area("Generated Script", value=result.get("script", ""), height=300)

        st.header("Thumbnail")
        thumb_url = result.get("thumbnail_url")
        if thumb_url:
            try:
                st.image(thumb_url, caption="Generated thumbnail", use_container_width=True)
                st.write(f"**Thumbnail URL:** {thumb_url}")
            except Exception as e:
                st.error(f"Could not display image: {e}")
                st.write(f"**Thumbnail URL:** {thumb_url}")
        else:
            st.write("No thumbnail URL returned.")

        st.header("Posting Schedule")
        st.write(f"**Recommended Day:** {result.get('post_day', '')}")
        st.write(f"**Recommended Time:** {result.get('post_time', '')}")

        # Download JSON
        st.header("Download")
        json_bytes = json.dumps(result, indent=2).encode("utf-8")
        st.download_button("Download result as JSON", data=json_bytes, file_name="content_result.json", mime="application/json")


if __name__ == "__main__":
    main()

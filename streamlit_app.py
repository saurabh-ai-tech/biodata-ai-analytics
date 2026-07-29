import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(
    page_title="AI Analytics Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Analytics Assistant")
st.caption("Ask questions about your MongoDB database in natural language.")

# -----------------------------
# Session State
# -----------------------------
if "thread_id" not in st.session_state:
    st.session_state.thread_id = "conversation-001"

if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Display Chat History
# -----------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if "table" in message:
            st.dataframe(
                pd.DataFrame(message["table"]),
                use_container_width=True
            )

        if "chart" in message:
            chart = message["chart"]

            if "visualization" in chart:
                chart = chart["visualization"]

            if chart["type"] == "bar":
                st.bar_chart(
                    pd.DataFrame(chart["data"])
                )

            elif chart["type"] == "line":
                st.line_chart(
                    pd.DataFrame(chart["data"])
                )

            elif chart["type"] == "area":
                st.area_chart(
                    pd.DataFrame(chart["data"])
                )

# -----------------------------
# Chat Input
# -----------------------------
prompt = st.chat_input(
    "Ask anything about your database..."
)

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = requests.post(
                API_URL,
                json={
                    "message": prompt,
                    "thread_id": st.session_state.thread_id
                }
            )

            result = response.json()

            answer = result.get(
                "answer",
                "No response generated."
            )

            st.markdown(answer)

            table = result.get("table")

            if table:

                df = pd.DataFrame(table)

                st.dataframe(
                    df,
                    use_container_width=True
                )

            chart = result.get("chart")

            if chart:

                if "visualization" in chart:
                    chart = chart["visualization"]

                if chart["type"] == "bar":
                    st.bar_chart(
                        pd.DataFrame(chart["data"])
                    )

                elif chart["type"] == "line":
                    st.line_chart(
                        pd.DataFrame(chart["data"])
                    )

                elif chart["type"] == "area":
                    st.area_chart(
                        pd.DataFrame(chart["data"])
                    )

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "table": table,
                    "chart": result.get("chart")
                }
            )
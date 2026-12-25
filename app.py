
import streamlit as st
import pandas as pd
import plotly.express as px

from agent import AgentWatch
from database.db import initialize_db, fetch_logs
from config import GROQ_API_KEY
from monitoring.detector import FailureDetector


st.set_page_config(
    page_title="AgentWatch",
    page_icon="🔍",
    layout="wide"
)

initialize_db()

st.title("🔍 AgentWatch")
st.caption("AI Agent Reliability & Failure Monitoring Platform")

st.divider()

st.subheader("Run AI Agent")

with st.form("agent_form"):

    user_task = st.text_area(
        "Enter your task",
        placeholder="Find customer 101 and check their delivery status..."
    )

    submitted = st.form_submit_button(
        "Run Agent",
        use_container_width=True
    )


if submitted:

    if not GROQ_API_KEY:

        st.error("Please configure your Groq API key in .env")

    elif not user_task.strip():

        st.warning("Please enter a task.")

    else:

        try:

            agent = AgentWatch()

            with st.spinner("AI Agent is executing..."):

                answer = agent.run(user_task)

            st.session_state["answer"] = answer

            st.session_state["logs"] = agent.logger.get_logs()

            st.session_state["report"] = (
                agent.detector.analyze(
                    agent.logger.get_logs()
                )
            )

            st.session_state["alerts"] = (
                agent.detector.get_alerts(
                    agent.logger.get_logs()
                )
            )

            with st.spinner("Analyzing execution reliability..."):

                st.session_state["explanation"] = (
                    agent.explain_failures()
                )

        except Exception as e:

            st.error(f"Agent execution error: {e}")


if "answer" in st.session_state:

    st.divider()

    st.subheader("Agent Response")

    st.write(st.session_state["answer"])

    report = st.session_state["report"]

    st.divider()

    st.subheader("Execution Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Tool Calls",
        report["total_calls"]
    )

    col2.metric(
        "Successful",
        report["successful_calls"]
    )

    col3.metric(
        "Failed",
        report["failed_calls"]
    )

    col4.metric(
        "Failure Rate",
        f'{report["failure_rate"]}%'
    )

    st.divider()

    st.subheader("Failure Alerts")

    alerts = st.session_state["alerts"]

    if alerts:

        for alert in alerts:
            st.error(alert)

    else:

        st.success("No execution failures detected.")

    st.divider()

    st.subheader("Execution Logs")

    logs = st.session_state["logs"]

    if logs:

        log_df = pd.DataFrame(logs)

        st.dataframe(
            log_df,
            use_container_width=True,
            hide_index=True
        )

        chart_df = log_df.groupby(
            ["tool_name", "status"]
        ).size().reset_index(name="count")

        fig = px.bar(
            chart_df,
            x="tool_name",
            y="count",
            color="status",
            barmode="group",
            title="Tool Execution Statistics"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    st.subheader("AI Failure Analysis")

    st.markdown(
        st.session_state["explanation"]
    )


st.divider()

st.subheader("Execution History")

history = fetch_logs(100)

if history:

    history_df = pd.DataFrame(history)

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No previous execution records available.")

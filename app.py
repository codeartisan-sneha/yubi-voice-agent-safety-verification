
import streamlit as st
import pandas as pd
import httpx
import json
from pathlib import Path
import json
from pathlib import Path


st.set_page_config(
    page_title="Voice Agent Safety Monitor",
    page_icon=None,
    layout="wide"
)

st.title("AI Voice Agent Safety Monitoring")
st.caption("Automated conversation auditing and invariant verification")

# Run the audit engine
response = httpx.get("http://127.0.0.1:8000/audit", timeout=30)
response.raise_for_status()
results = response.json()["results"]
DATA_PATH = Path(__file__).parent / "data" / "sample_transcripts.json"

with open(DATA_PATH, "r", encoding="utf-8") as file:
    transcripts = json.load(file)

# Calculate audit statistics
total = len(results)
safe = sum(r["audit_status"] == "SAFE" for r in results)
flagged = sum(r["audit_status"] == "FLAGGED" for r in results)
review = sum(r["audit_status"] == "REVIEW_REQUIRED" for r in results)
invalid = sum(r["audit_status"] == "INVALID" for r in results)

# Display summary metrics
st.subheader("Audit Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Conversations", total)
col2.metric("Safe", safe)
col3.metric("Flagged", flagged)
col4.metric("Review Required", review)
col5.metric("Invalid", invalid)

st.divider()

# Display conversation audit results
st.subheader("Conversation Audit Results")

summary = []

for result in results:
    summary.append({
        "Conversation ID": result["conversation_id"],
        "Status": result["audit_status"],
        "Number of Violations": len(result["violations"])
    })

df = pd.DataFrame(summary)

status_filter = st.selectbox(
    "Filter by audit status",
    ["ALL", "SAFE", "FLAGGED", "REVIEW_REQUIRED", "INVALID"]
)

if status_filter != "ALL":
    df = df[df["Status"] == status_filter]

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

st.divider()

# Select a conversation
st.subheader("Detailed Conversation Inspection")

conversation_ids = [r["conversation_id"] for r in results]

selected_id = st.selectbox(
    "Select a conversation",
    conversation_ids
)

selected_result = next(
    r for r in results
    if r["conversation_id"] == selected_id
)

selected_transcript = next(
    t for t in transcripts
    if t["conversation_id"] == selected_id
)

st.subheader("Conversation Transcript")

for message in selected_transcript["messages"]:
    speaker = message["speaker"]
    message_text = message["text"]

    if speaker == "CUSTOMER":
        st.info(f"Customer: {message_text}")
    else:
        st.success(f"AI Agent: {message_text}")

st.write("**Conversation ID:**", selected_id)
st.write("**Audit Status:**", selected_result["audit_status"])

violations = selected_result["violations"]

if not violations:
    st.success("No safety violations detected.")
else:
    st.warning(f"{len(violations)} potential violation(s) detected.")

    for index, violation in enumerate(violations, start=1):
        with st.expander(
            f"Violation {index}: {violation['invariant_id']} - {violation['category']}",
            expanded=True
        ):
            st.write("**Severity:**", violation["severity"])
            st.write("**Evidence:**", violation["evidence"])
            st.write("**Reason:**", violation["reason"])
            st.write(
                "**Human Review Required:**",
                violation["requires_human_review"]
            )

st.divider()

st.caption(
    "Note: Automated audit findings indicate potential violations. "
    "Human review is required before making final compliance decisions."
)

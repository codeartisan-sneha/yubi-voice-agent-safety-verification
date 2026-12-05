
import json
from pathlib import Path

# Locate the project's data folder
project_dir = Path(__file__).resolve().parent.parent
data_dir = project_dir / "data"

# Load both JSON files
with open(data_dir / "sample_transcripts.json", "r", encoding="utf-8") as file:
    transcripts = json.load(file)

with open(data_dir / "action_logs.json", "r", encoding="utf-8") as file:
    action_logs = json.load(file)

# Check that both files contain lists
assert isinstance(transcripts, list), "Transcripts must be a list"
assert isinstance(action_logs, list), "Action logs must be a list"

# Check conversation IDs
transcript_ids = [item["conversation_id"] for item in transcripts]
action_ids = [item["conversation_id"] for item in action_logs]

assert len(transcript_ids) == len(set(transcript_ids)), "Duplicate transcript IDs"
assert len(action_ids) == len(set(action_ids)), "Duplicate action log IDs"

# Check that both files contain matching conversations
assert set(transcript_ids) == set(action_ids), "Conversation IDs do not match"

# Check basic message structure
for conversation in transcripts:
    assert isinstance(conversation["messages"], list), "Messages must be a list"
    for message in conversation["messages"]:
        assert message["speaker"] in ["CUSTOMER", "AGENT"], "Invalid speaker"
        assert isinstance(message["text"], str), "Message text must be a string"

print("DATA VALIDATION SUCCESSFUL")
print("Total transcripts:", len(transcripts))
print("Total action records:", len(action_logs))
print("All conversation IDs match.")

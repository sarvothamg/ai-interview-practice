"""Standalone fictional offline personal lab."""
import re
QUESTIONS={
    "linux":{"prompt":"Explain how you would investigate a service that stopped responding.","concepts":["logs","service status","network","rollback"]},
    "automation":{"prompt":"Explain how you would make an automation change safe and repeatable.","concepts":["idempotent","test","approval","rollback"]},
    "network":{"prompt":"Explain what you would check if two lab hosts cannot communicate.","concepts":["routing","firewall","dns","subnet"]}
}
def mock_interview(topic, answer):
    """Practice only; a keyword rubric, not an interviewer or skill certification."""
    q=QUESTIONS[topic]; normalized=answer.lower()
    matched=[c for c in q["concepts"] if re.search(r"\b"+re.escape(c)+r"\b",normalized)]
    return {"question":q["prompt"],"matched":matched,"review_next":[c for c in q["concepts"] if c not in matched],
            "rubric_percent":round(100*len(matched)/len(q["concepts"])), "mode":"mock practice only"}

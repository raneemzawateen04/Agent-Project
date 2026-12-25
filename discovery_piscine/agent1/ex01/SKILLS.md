# SKILLS.md — HR Recruiter


## Chosen Approach

The system prompt defines the AI's role and establishes fixed rules for the response format and length. It prevents the AI from choosing a different structure for each candidate summary. This is important because consistent output makes it easier to compare and process multiple candidate profiles.


## Chosen Format

**System prompt used:**

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

**Why I chose this format:**

I chose this format because its consistent field names make candidate information easier to extract programmatically by ATS software.
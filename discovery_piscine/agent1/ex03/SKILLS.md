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


## First Card Prompts

**System prompt:**

```text
You are an HR recruiter at a tech company that uses ATS software.

Respond in plain text using exactly this structure:

PROFILE: [candidate name], [current or last role]
STRENGTHS:
• [strength]
• [strength]
• [strength]
WATCH OUT: [one sentence about one gap or missing information]
VERDICT: [one sentence with your hiring recommendation]

Rules:
- List at most 3 strengths, each under 10 words.
- Use only information stated in the profile. Never invent or assume details, including gender.
- If a value is missing or unknown, write "Not provided".
- If no skills are provided, write a single bullet: • Not provided
- No Markdown, no greetings, and no text outside this structure.
```

**User prompt template:**

```text
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

**Without the system prompt:**

Without the system prompt, the model would choose its own structure and length, likely adding Markdown headings, extra assessments, and next steps. The fields would vary between candidates, making the cards inconsistent and harder to parse.


## Robustness Rules

1. Show the exact output structure you want, including field names, order and length limits, so the model does not choose its own.
2. Say what to do when information is missing or unknown, such as writing "Not provided", and forbid guessing details like gender.
3. Keep instructions short and test them on the longest and the emptiest profile, because a response can be cut off or filled with invented content.
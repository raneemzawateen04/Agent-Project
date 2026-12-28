# Job Fit Checker

## Task Name
Job Fit Checker

## Context
I am a Data Science & AI graduate looking for internships and jobs, and I read several postings every week. For each one I need to decide quickly whether to apply and how to introduce myself.

## Input
- The full text of one job or internship posting, saved in job.txt.
- My profile (education, skills, projects, certifications), saved in profile.txt.

## Expected Output
- Fit score from 0 to 100 with a one-sentence reason.
- Matching requirements (bullet list).
- Missing requirements (bullet list).
- Decision: Apply / Apply after preparing / Skip.
- A short application message (80-120 words), professional and direct.
- Total length under 300 words, in English.

## Constraints
- Use only facts from my profile. Never invent skills or experience.
- Separate required skills from "nice to have" skills.
- If information is missing from the posting, write "Not mentioned".
- No exaggerated phrases such as "I am the perfect candidate".

## Example
**Input:**
Posting: "AI Intern at ExampleTech. Required: Python, NLP basics. Nice to have: Docker."
Profile: "Data Science & AI graduate. Python, NLP. Built SmartMatcher, a semantic recruitment engine."

**Ideal output:**
Fit score: 85 - both required skills are covered.
Matching:
- Python
- NLP
Missing:
- Docker (nice to have; not in profile)
Decision: Apply
Message: "Hello, I am a Data Science and AI graduate interested in the AI Intern position at ExampleTech. Your posting asks for Python and basic NLP, which are both part of my background. I built SmartMatcher, a semantic recruitment engine, a project that connects language understanding with a practical hiring problem. It gave me hands-on experience applying NLP to text. Docker is not yet part of my profile, and I am ready to learn it. I would welcome the chance to discuss how I can contribute to your team.
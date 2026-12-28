# AI News Digest

## Task Name
AI News Digest

## Context
AI changes quickly, and I follow it every week to stay current for my field and my job search. I care most about data analysis, machine learning, data mining and AI agents, and I need to know what matters to me without reading everything in full.

## Input
- A text file named articles.txt with 1 to 5 AI articles or announcements that I collected, each with its source and date.

## Expected Output
For each item:
- Title, source, date.
- What happened (2 sentences, simple English).
- Why it matters for data analysis, machine learning, data mining or AI agents (1 sentence). If it is not related to any of them, say so.

End with "Worth learning next": one skill or tool mentioned in the items.
Maximum 80 words per item.

## Constraints
- Use only the provided text. Do not add news from the model's own memory.
- Never invent a source, date or number; write "Not mentioned".
- Mark company claims as claims ("The company says...").
- Neutral tone, no hype.

## Example
**Input:**
"Source: ExampleBlog, 2026-12-20. ExampleLab released a small open model that it says runs on a laptop."

**Ideal output:**
ExampleLab releases a small model - ExampleBlog, 2026-12-20
What happened: ExampleLab released a small open model. The company says it runs on a laptop.
Why it matters: for AI agents, you could test this model in a small agent project without paid hardware.
Worth learning next: running models locally.
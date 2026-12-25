## Format Robustness

**Which candidate broke the format:**
In an earlier run, the labeled card for Dr. Amina Osei (Candidate 2, the longest profile) came back empty, and the prose card for Sophie Bernard was cut off mid-sentence. The likely cause was the 400-token limit, which also includes the model's reasoning. I shortened the task by using the first 3 listed skills and asking for a direct answer, and all 6 cards were then complete.

**How I handled the incomplete profile:**
The prompt tells the model to use only stated information, write "Not provided" for missing values, and use a single "Not provided" bullet when there are no skills. Candidate 3 kept the structure without invented details.

**How I adapted the prompt for the prose version:**
I kept the same information and accuracy rules, but replaced the labeled structure with one paragraph of four short sentences, with no labels, bullet points or Markdown.
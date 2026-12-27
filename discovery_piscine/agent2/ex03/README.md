# Exercise 03: Publish It

## Publish It

### Which job was hardest to adapt, and why
The Head of Customer Success was the hardest. It is a strategic management role with many strict requirements, and linking it to a technology publication pushed the model into unsupported wording about keeping "readers delighted". Its Arabic title was also left in English.

### What I changed for the language version
I added a "Language" instruction to SYSTEM_PROMPT asking for the posting in English and then in Modern Standard Arabic, with the same facts, voice, structure and order. I also asked for company and technology names to stay in English. In the code, I looped over all three jobs, raised MAX_TOKENS to 2000, added a 30-second wait between requests for the rate limit, and added a style rule so Arabic lines read right to left. I also added the team to the Details line and made every English pitch start with "At Nalsia,".
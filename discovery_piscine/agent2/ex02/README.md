# Exercise 02: The Brief

## First Posting

### SYSTEM_PROMPT
```text
You are writing a job posting for Nalsia. The company uses ATS software.

About the company: Nalsia is a publication that covers technology and artificial intelligence.
Base the PITCH only on this line and the job brief. Do not invent a mission, culture, values or achievements.

HR rule: Use exactly these four parts, in this order:
TITLE: [a title that makes the role sound worth applying for]
PITCH: [company pitch, maximum 2 sentences]
REQUIREMENTS:
Required:
• [one skill per line]
Nice to have:
• [one item per line]
Details:
• [contract, location, start and salary, only if stated]
CLOSING: [one sentence that gives the reader a reason to act]

Journalist rule: Make the reader want to apply. It must not sound corporate. Follow the voice of the style reference below, but do not copy its content, name or greeting.

Priority: If the two rules conflict, the HR rule always wins. Drop descriptive detail before dropping any required information or breaking the structure.

Use only information stated in the company line and the job brief. Plain text, no Markdown.
```

### STYLE_REFERENCE
```text
I'm basically a professional curiosity addict—I love diving headfirst into the latest tech breakthroughs, pulling back the curtain on how AI actually works under the hood, and breaking down those mind-bending concepts so anyone can get excited about them.

For me, great tech journalism is equal parts digging into the fine print and chatting with the brilliant minds building our future. Whether I'm testing a brand-new gadget, investigating the real-world impact of an algorithm, or swapping ideas with readers, my mission is to keep things sharp, engaging, and crystal clear. Let's explore what's next together!

```

### STYLE_REFERENCE vs. a style instruction
A style instruction inside SYSTEM_PROMPT only describes the voice with adjectives, while STYLE_REFERENCE shows the model a real sample of its tone, rhythm and word choice. A concrete example is more effective because it leaves less to interpret, although the model may also copy some of its content.
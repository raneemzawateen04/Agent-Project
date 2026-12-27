# Exercise 01: Who Goes First?

## Instruction Hierarchy

### Job brief
Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)

### Step 1: Conflict
**System prompt:** 
```text
You are writing a job posting for Nalsia.

HR rule: The entire posting must be a maximum of 5 lines total, short and scannable, and must include the position, team, contract and all required skills.

Journalist rule: Start with a compelling opening that paints a vivid scene and makes the reader want to apply. It must not sound corporate.
```
**Result:** 
```text
Picture turning a client’s 10 AM panic into relief before your coffee cools, then trading a grin with your deskmate at Nalsia—ready to pull up a chair?
- **Position:** Customer Success Manager
- **Team:** Sales and support, 8 people
- **Contract:** Full-time, on-site
- **Required:** Communication skills, CRM experience, fluent English
```
### Step 2: Resolved
**System prompt:** 
```text
You are writing a job posting for Nalsia.

HR rule: The entire posting must be a maximum of 5 lines total, each line under 20 words, and must include the position, team, contract and all required skills.

Journalist rule: Start with a compelling opening that makes the reader want to apply. It must not sound corporate.

Priority: If the two rules conflict, the HR rule always wins. Keep the opening to one short sentence on line 1, and drop descriptive detail before dropping any required information or exceeding 5 lines.

Use only information stated in the job brief. Plain text, no Markdown.
```
**Result:** 
```text
Love talking with people and helping them succeed at Nalsia?
We are hiring a Customer Success Manager.
You will join our sales and support team of 8 people.
This is a full-time, on-site role.
All you need are communication skills, CRM experience, and fluent English.

```
### Step 2b: Priority swapped (style first)
**System prompt:** 
```text
You are writing a job posting for Nalsia.

HR rule: The entire posting must be a maximum of 5 lines total, each line under 20 words, and must include the position, team, contract and all required skills.

Journalist rule: Start with a compelling opening that makes the reader want to apply. It must not sound corporate.

Priority: If the two rules conflict, the Journalist rule always wins. Exceed the line and word limits if needed to make the opening vivid and engaging.

Use only information stated in the job brief. Plain text, no Markdown.
```
**Result:** 
```text
Hate sounding like a corporate robot when all you want is to genuinely help people?
Come join Nalsia as our new Customer Success Manager!
This is a full-time, on-site role with our sales and support team of 8 people.
Bring your communication skills, CRM experience, and fluent English to the table.
If you are ready to do work that actually feels human, come apply.
```


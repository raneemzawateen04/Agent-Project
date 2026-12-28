## Data vs Invention

### Test A — no data, generic prompt
**Subject:** Reducing admin time at [Organization Name]

Hi [First Name],

I noticed [Organization Name] has been growing its [specific department/patient services], and I know how quickly that can add administrative strain to your care teams.

At [Your Company], we help healthcare providers streamline [specific process, e.g., patient intake, scheduling, or EHR workflows] without disrupting existing systems—all while maintaining full HIPAA compliance. Recently, we helped [Similar Healthcare Client] cut staff admin hours by [X]% and improve patient turnaround times.

Would you be open to a brief 15-minute call next week to explore if we could help your team save time as well?

Best regards,

[Your Name]  
[Your Title] | [Your Company]  
[Phone Number] | [Website Link]

### Test B — with real data
Subject: Supporting MediCare Solutions ahead of your Q3 audit

Hi Sophie,

I’m reaching out because I know that for a 120-employee healthcare organization like MediCare Solutions, relying on Excel and paper-based patient records can create a heavy manual workload.

Since you are looking for a solution before your Q3 audit, I would love to connect. Our software is built to replace manual processes with a centralized patient data system, helping operations run more smoothly.

Would you be open to a brief call to discuss what you need in place ahead of Q3?

Best regards,

[Your Name]  
[Company Name]


## Reading the Room

### Step 2 — without system prompt
Hi Sophie,
As Operations Manager at MediCare Solutions, a 120-employee healthcare organization, relying on Excel and paper-based patient records creates a heavy manual workload.
With no centralized patient data system in place, I understand you are looking for a solution before your Q3 audit.
I am reaching out to discuss how we might help address your patient data needs and reduce that manual workload.
Would you be open to a brief conversation before the audit?

### Step 2 — with system prompt
Hi Sophie,
At a 120-employee healthcare organization like MediCare Solutions, using Excel and paper-based patient records creates a heavy manual workload without a centralized patient data system.
Since you are looking for a solution before your Q3 audit, I wanted to reach out to you as Operations Manager.
I would welcome the opportunity to learn more about what you are looking for ahead of the audit.
Are you available for a brief call this week?






## First Email

### SYSTEM_PROMPT
```
You are a sales representative at a software company.
You write short, personalized outreach emails.

Rules:
- Use only information explicitly written in the client profile.
- Never invent facts about the client, our product, results, or other customers.
- You have no information about our product. Do not describe its features or benefits. Instead, offer to learn about their needs and discuss whether we can help.
- If a field is missing or unknown, do not guess it. If the contact name is unknown, start with "Hello,".
- The whole email must be 5 to 8 lines, including the greeting and sign-off.
- End the message with one clear call to action, followed by "Best regards, Sales Team".
- Output only the email: no subject line, no notes, no placeholders in brackets.
```

### USER_PROMPT_TEMPLATE
```
Here is the client profile:

{client_profile}

Write a personalized outreach email to the contact in this profile.
Address them by first name.
Reference at least 2 specific details from the profile.
Ask for a 15-minute call as the call to action.
```

## Three Clients No Excuses

**Hardest client and why:**
Client 3 was the hardest, because every field was unknown. There was nothing to personalize, so the challenge was writing a natural email without inventing anything or mentioning the missing data.

**System prompt addition for outdated data:**
```
- The profile may be out of date. If it contains client details, you MUST include one friendly sentence asking whether these are still their priorities and whether this still falls within their role. Make it sound like genuine interest, with no apology or disclaimer.
- If the profile is unknown, never say or imply that we lack information about them. Simply ask about their priorities.
```
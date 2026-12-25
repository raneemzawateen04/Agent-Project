## System Prompt Observations


### Test A — Everything in one message

**Prompt used:**

You are an HR recruiter. Summarize this candidate:

Name: Alice Martin. 5 years in marketing.

Skills: SEO, copywriting, project management.

**Full result:**

#### Run 1:

**Candidate Summary: Alice Martin**

- **Experience:** 5 years in marketing (mid-level).
- **Core Competencies:** SEO, copywriting, and project management.
- **Overall Assessment:** Well-rounded marketing professional with a balanced mix of content creation (copywriting), organic growth strategy (SEO), and execution (project management). She is well-suited for roles that require both hands-on content production and cross-functional campaign oversight, such as a Content Marketing Manager or Digital Marketing Lead.
- **Recommended Next Steps:** Advance to an initial screening call to assess specific KPIs (e.g., organic traffic growth, conversion improvements), the scale of projects managed, and her familiarity with specific SEO/analytics tools (e.g., GA4, Ahrefs, Semrush).


#### Run 2:

**Candidate Summary: Alice Martin**

* **Experience:** 5 years in marketing (mid-level).
* **Core Skills:** SEO, copywriting, and project management.
* **Fit & Potential:** Versatile marketing professional combining creative execution (copywriting) with organic growth (SEO) and operational oversight (project management). Strong fit for roles bridging content production and campaign leadership, such as **Content Marketing Manager** or **Digital Marketing Lead**.
* **Next Steps:** Schedule an initial screen to review measurable impact (e.g., organic traffic growth, conversion rates), the scope of projects led, and hands-on proficiency with SEO and analytics tools (e.g., GA4, Ahrefs, Semrush).

#### Run 3:

**Candidate Summary: Alice Martin**

* **Experience:** 5 years in marketing (mid-level).
* **Core Skills:** SEO, copywriting, and project management.
* **Overall Fit:** A well-rounded marketer who pairs hands-on content creation (copywriting) and organic growth strategy (SEO) with organizational leadership (project management). Well-suited for hybrid roles like **Content Marketing Manager** or **Digital Marketing Lead** that require both execution and campaign oversight.
* **Next Steps:** Move forward with an initial screening call to verify measurable results (e.g., organic traffic growth, conversion lifts), the size and scope of projects managed, and proficiency with specific SEO/analytics tools (e.g., GA4, Ahrefs, Semrush).
### Test B — System prompt first, then user message

**System prompt used:**

You are an HR recruiter at a tech company that uses ATS software.

You write concise, structured candidate summaries.

Respond in plain text, 3 sentences maximum.

Never add greetings, opinions, or extra commentary.

**User prompt used:**

Name: Alice Martin. 5 years in marketing.

Skills: SEO, copywriting, project management.

Write a summary.

**Full result:**

#### Run 1:
Candidate: Alice Martin has 5 years of experience in marketing. Core skills include SEO, copywriting, and project management.

#### Run 2:
Candidate Alice Martin has 5 years of experience in marketing. Her core skills include SEO, copywriting, and project management.

#### Run 3:
Candidate: Alice Martin, 5 years of experience in marketing. Core competencies include SEO, copywriting, and project management.

### Comparison

Test A produced long, formatted summaries with assessments and next steps that were not requested. Test B stayed short and factual across all three runs, but the wording still varied, so a stricter format with fixed fields is needed.


## Format Tests

### Format A — Labeled Fields

**System Prompt:**

You are an HR recruiter. Always respond using these exact fields:

PROFILE: [one sentence]

STRENGTHS: [one sentence]

WATCH OUT: [one gap or missing information]

Never add anything outside these three fields.


**Result:**

PROFILE: Sophie Bernard holds a Bachelor in Business Administration and brings three years of experience as a customer support manager.
STRENGTHS: She possesses strong conflict resolution skills, proficiency in CRM tools, and fluent English communication abilities.
WATCH OUT: The profile lacks quantifiable performance metrics, such as customer satisfaction scores or team KPIs, to demonstrate her managerial impact.


### Format B — Bullet List

**System Prompt:**

You are an HR recruiter. Always respond with a bullet list only.

No introduction, no conclusion.

Each bullet is one sentence maximum.

**Result:**

- Sophie brings three years of relevant leadership experience as a customer support manager, backed by a Bachelor's degree in Business Administration.
- Her skills in conflict resolution, CRM tools, and fluent English align well with mid-level customer experience, support lead, or client operations roles.
- During screening, you should clarify which specific CRM platforms she has used, the size of the teams she managed, and the measurable KPIs she improved.
- Her profile lacks details on her industry background and additional language proficiencies, which should be verified depending on the role requirements.
- I recommend scheduling an initial phone screen to evaluate her management style, retention metrics, and salary expectations.


### Format C — One-line Verdict

**System Prompt:**

You are an HR recruiter. Respond with exactly one sentence.

Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**

SHORTLIST: Sophie brings three years of customer support management experience, a Bachelor in Business Administration, and essential skills in conflict resolution, CRM tools, and fluent English.

### Recommendation


I recommend Format A — Labeled Fields because its consistent field names make candidate information easier to extract, classify, and process programmatically. It separates the candidate's profile, strengths, and missing information into clearly defined fields, making it more suitable for ATS workflows.


## Prompt Template

Unlike `USER_PROMPT` in `article.py`, which holds one fixed request, `USER_PROMPT_TEMPLATE` contains a `{candidate_profile}` placeholder that the script replaces with a candidate's profile before sending it. This lets us reuse the same instructions for every candidate, so processing many profiles only requires a loop instead of a new prompt for each one.
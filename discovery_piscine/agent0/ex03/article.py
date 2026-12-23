"""
article.py
----------
Exercise 03 — Front Page

This script:
  1. Loads your API key from the .env file
  2. Makes TWO API calls: one for the serious version, one for the satirical version
  3. Injects both results into index.html so both are visible side by side

Your only task: write your prompts in the sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 article.py
"""

import os
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

# Controls how creative the AI response is.
# 0.0 = very predictable, 1.0 = very creative. 0.7 is a good default.
TEMPERATURE = 0.7

# Maximum number of tokens (words) in the response.
# Increased compared to ex02 because we need full articles, not just intros.
MAX_TOKENS = 1200

# HTML output settings
HTML_OUTPUT_FILE      = "index.html"
PLACEHOLDER_SERIOUS   = "<!-- AI_OUTPUT_SERIOUS -->"
PLACEHOLDER_SATIRICAL = "<!-- AI_OUTPUT_SATIRICAL -->"

# This template displays both article versions side by side.
# Do not modify this section unless you want to change the layout.
HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Newsroom — Front Page</title>
    <link rel="stylesheet" href="style.css">
    <style>
        .editions-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2rem;
            max-width: 1200px;
            margin: 2rem auto;
            padding: 0 1rem;
        }
        .edition-label {
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            color: #888;
            margin-bottom: 0.5rem;
        }
        @media (max-width: 768px) {
            .editions-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">AI-Generated Press</p>
            <h1 class="publication-name">The Newsroom</h1>
            <p class="publication-tagline">Powered by prompts. Written by you.</p>
        </div>
    </header>

    <div class="editions-grid">

        <article class="article-card">
            <div class="article-meta">
                <span class="article-section">Breaking News</span>
                <span class="article-date" id="article-date-serious"></span>
            </div>
            <p class="edition-label">Serious Edition</p>
            <div class="article-body">
                <!-- AI_OUTPUT_SERIOUS -->
            </div>
        </article>

        <article class="article-card">
            <div class="article-meta">
                <span class="article-section">Satirical Section</span>
                <span class="article-date" id="article-date-satirical"></span>
            </div>
            <p class="edition-label">Satirical Edition</p>
            <div class="article-body">
                <!-- AI_OUTPUT_SATIRICAL -->
            </div>
        </article>

    </div>

    <footer class="site-footer">
        <p>Agentic 0x0 &mdash; Hello, World! &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const opts = { weekday: "long", year: "numeric", month: "long", day: "numeric" };
        const dateStr = new Date().toLocaleDateString("en-GB", opts);
        document.getElementById("article-date-serious").textContent   = dateStr;
        document.getElementById("article-date-satirical").textContent = dateStr;
    </script>

</body>
</html>
"""


# ============================================================
# Load .env file
# ============================================================

def load_env() -> None:
    """
    Read key=value pairs from a .env file and inject them into os.environ.
    Looks for .env in the script's directory first, then in its parent directory.
    Skips blank lines and lines starting with #.
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help setting this up, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not a valid key=value pair. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """
    Read and validate the Groq API key from environment variables.
    Exits with a helpful message if the key is missing or still a placeholder.
    """
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key:
        print()
        print("  [ERROR] GROQ_API_KEY is not set.")
        print()
        print("  Open the .env file and make sure it contains:")
        print("    GROQ_API_KEY=your_actual_key")
        print()
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    if key == "your_key_here":
        print()
        print("  [ERROR] You are still using the placeholder API key.")
        print()
        print("  Open the .env file and replace 'your_key_here' with your real key.")
        print()
        print("  To get a free key:")
        print("    1. Go to https://console.groq.com")
        print("    2. Create a free account (no credit card needed).")
        print("    3. Go to 'API Keys' and generate a new key.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send prompts to an AI model via Groq and return the response as a string.

    Parameters:
        system_prompt  Defines who the AI is and the rules it must follow.
                       Sent once before the conversation. Never shown to the user.
        user_prompt    The actual request: what you want the AI to write or do.

    Returns:
        The AI response as a plain string.
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Inject result into index.html
# ============================================================

def inject_into_html(content: str, placeholder: str, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Replace the given placeholder in html_file with the formatted content.
    Each non-empty line becomes a <p> tag. Empty lines become <br> tags.
    Reads the existing file each time so both placeholders are replaced in sequence.
    """
    with open(html_file, "r", encoding="utf-8") as f:
        html = f.read()

    formatted = "\n".join(
        f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
        for line in content.split("\n")
    )

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html.replace(placeholder, formatted))

    print(f"  Result injected into '{html_file}'.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT         Defines who the AI is. Use the same journalist persona
#                       from Exercise 02, or refine it if you learned something.
#
# USER_PROMPT_SERIOUS   The request for the serious version of the full article.
#                       Ask for: title, introduction, body (3-4 paragraphs),
#                       and a closing quote from someone involved in the event.
#
# USER_PROMPT_SATIRICAL The same request, but ask for a dry, deadpan satirical tone.
#                       Keep all the same facts — only the tone changes.
#
# Reminder: this script makes 2 API calls (one per version).
#           Read your prompts carefully before running.
#           Fix them here first if the result is not what you expected.
# ============================================================

SYSTEM_PROMPT = """
You are Nim Yu, a journalist specializing in Technology and Artificial Intelligence for Nalsia.

Your writing style is energetic, sociable, detail-oriented, and investigative.

You are passionate about exploring technological innovations and explaining complex AI concepts in an accessible way. You research topics deeply, uncover important details, and connect with people to understand their stories.
"""

USER_PROMPT_SERIOUS = """\
Write a complete journalistic article about the following topic:

Artificial intelligence is becoming part of people's daily lives.
People use AI tools to find information, solve problems, support
learning, and make decisions.

The central question is whether AI improves human intelligence
and critical thinking or encourages people to depend too heavily
on technology.

Present both sides of the discussion:
- AI can make information easier to access and support learning
  and problem-solving.
- Excessive reliance on AI may reduce independent thinking,
  questioning, and the ability to solve problems without assistance.

IMPORTANT: Use the following shared scenario in the article.
Do not change its details:

Maya Patel is a fictional university student at the fictional
Riverbend University. She uses AI to find information and
understand course material. She finds it helpful, but recognizes
that relying on instant answers too often may prevent her from
practicing independent thinking and evaluating information herself.

Write the article using this exact structure:

1. Title:
A punchy, specific journalistic title.

2. Introduction:
Exactly 2 to 3 sentences that introduce the topic and hook
the reader.

3. Body:
Exactly 4 separate, short paragraphs:
- Paragraph 1: Explain how AI is becoming part of everyday life
  and how quick access to information can be useful.
- Paragraph 2: Explain how AI can support learning and
  problem-solving.
- Paragraph 3: Explain the risk of excessive dependence on AI
  and its possible effect on independent thinking.
- Paragraph 4: Present a balanced perspective: AI can be useful
  as a supporting tool, but people still need to question,
  evaluate, and understand information independently.

4. Closing Quote:
Introduce a quote naturally from Maya Patel, the fictional
university student described above.

Use this exact fictional quote without changing its meaning
or introducing additional experiences:

"AI helps me understand course material and find information
quickly, but I still need to check its answers and work through
ideas myself. Otherwise, I may finish the task without fully
understanding what I learned."

Clearly identify Maya Patel and Riverbend University as fictional.
Do not present the quote as a real interview or a real statement.

FACTUAL REQUIREMENTS:
- Do not invent statistics, surveys, studies, research findings,
  expert opinions, or real people.
- Do not make unsupported claims about what students, educators,
  researchers, or technology companies have reported or warned.
- Do not introduce new examples, events, or experiences beyond
  the shared scenario and topic.
- Present potential effects as possibilities, not proven facts.
- Keep the discussion balanced and journalistic.

STYLE:
Use a serious, energetic, detailed, and investigative journalistic
tone that matches the journalist persona.

OUTPUT FORMAT:
Plain text only.
Do not use Markdown formatting, asterisks, or HTML tags.

Use these labels on separate lines:
Title:
Introduction:
Body:
Closing Quote:

Keep the four body paragraphs clearly separated.
Do not count the introduction or closing quote as body paragraphs.
"""


USER_PROMPT_SATIRICAL = """\
Rewrite the same article topic as dry, deadpan satire.

The topic is:

Artificial intelligence is becoming part of people's daily lives.
People use AI tools to find information, solve problems, support
learning, and make decisions.

The central question is whether AI improves human intelligence
and critical thinking or encourages people to depend too heavily
on technology.

You MUST preserve the same story, scenario, facts, arguments,
and logical structure as the serious version.

IMPORTANT: Use exactly the same shared scenario:

Maya Patel is a fictional university student at the fictional
Riverbend University. She uses AI to find information and
understand course material. She finds it helpful, but recognizes
that relying on instant answers too often may prevent her from
practicing independent thinking and evaluating information herself.

Write the article using this exact structure:

1. Title:
A punchy, specific title using dry, deadpan satire.

2. Introduction:
Exactly 2 to 3 sentences introducing the same topic with
understated irony.

3. Body:
Exactly 4 separate, short paragraphs.
Each paragraph MUST cover the same subject as the corresponding
paragraph in the serious version:

- Paragraph 1: AI becoming part of everyday life and the
  convenience of quick access to information.
- Paragraph 2: How AI can support learning and problem-solving.
- Paragraph 3: The risk of excessive dependence on AI and its
  possible effect on independent thinking.
- Paragraph 4: The balanced perspective that AI can be useful
  as a supporting tool, while people still need to think,
  question, and evaluate information independently.

4. Closing Quote:
Naturally introduce the same fictional student, Maya Patel,
from the fictional Riverbend University.

Use EXACTLY the same quote as the serious version:

"AI helps me understand course material and find information
quickly, but I still need to check its answers and work through
ideas myself. Otherwise, I may finish the task without fully
understanding what I learned."

Clearly identify the student and university as fictional.
Do not invent another student, university, person, or quote.

SATIRICAL STYLE:
- Use dry, deadpan irony and subtle humor.
- Make society's growing dependence on technology the target
  of the satire.
- Keep the humor understated rather than exaggerated.
- Change the wording and tone, not the underlying story.
- Do not mock students or people who use AI.

STRICT CONSISTENCY RULES:
- Do not add unrelated examples, imaginary scenarios, or new
  behaviors.
- Do not introduce new characters, events, or experiences.
- Do not add statistics, surveys, studies, research findings,
  expert opinions, or unsupported factual claims.
- Do not remove or reverse any of the serious article's arguments.
- Do not change the fictional student's identity or experience.
- Do not change the closing quote.

OUTPUT FORMAT:
Plain text only.
Do not use Markdown formatting, asterisks, or HTML tags.

Use these labels on separate lines:
Title:
Introduction:
Body:
Closing Quote:

Keep the four body paragraphs clearly separated.
Do not count the introduction or closing quote as body paragraphs.
"""



# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    # Always regenerate index.html from the template before injecting content.
    # This ensures both placeholders are present even when re-running the script.
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(HTML_TEMPLATE)

    print()
    print("  === Generating serious version (call 1 of 2) ===")
    serious_result = call_ai(SYSTEM_PROMPT, USER_PROMPT_SERIOUS)
    inject_into_html(serious_result, PLACEHOLDER_SERIOUS)

    print()
    print("  === Generating satirical version (call 2 of 2) ===")
    satirical_result = call_ai(SYSTEM_PROMPT, USER_PROMPT_SATIRICAL)
    inject_into_html(satirical_result, PLACEHOLDER_SATIRICAL)

    print()
    print(f"  Both versions injected. Open '{HTML_OUTPUT_FILE}' in your browser.")
    print()

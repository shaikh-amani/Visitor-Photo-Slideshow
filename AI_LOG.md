# AI usage log

This is a sample log for the development workflow. Replace or supplement it with the exact prompts, tools, observations and changes from your own work before submission. Do not claim that an AI interaction happened if it did not.

## Key prompts / interactions
1. "Suggest a simple architecture for a visitor photo slideshow using Python and a small database."
2. "Create a Flask visitor form with name, multiple image upload and consent."
3. "Add returning visitor lookup using a normalized name."
4. "Validate image extensions and enforce a 5 MB per-file size limit."
5. "Create a JSON endpoint that returns image URLs for a slideshow."
6. "Write a browser slideshow that changes images every seven seconds."
7. "Document assumptions, privacy risks and a manual test plan."
8. "Review the upload flow for filename collisions and unsafe original filenames."

## AI mistakes noticed and fixes
- **Mistake 1 — trusting original filenames:** An initial approach could save uploads using the visitor's original filename, allowing collisions when two visitors upload `photo.jpg`. Fix: use a random UUID filename and retain only the validated extension.
- **Mistake 2 — assuming a name proves identity:** A name-only match can combine two different people with the same name. Fix: document this limitation and recommend verified phone/email or a visitor-issued identifier for a production system.

## Reflection
AI-generated code must be reviewed and tested. I checked the route flow, validation rules, database relationships and slideshow polling, and documented limitations that should be addressed before real public use.

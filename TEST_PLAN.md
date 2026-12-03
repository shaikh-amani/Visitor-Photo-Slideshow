# Test plan

Run `pytest` for the basic automated tests. Then run the app and perform the manual tests below. Fill in the Result column with your actual observed result before submitting.

| # | Test | Expected result | Result |
|---|---|---|---|
| 1 | Open `/` | Visitor upload form loads | To be tested |
| 2 | Submit without a name | Validation message; no upload | To be tested |
| 3 | Submit without consent | Consent required message | To be tested |
| 4 | Upload a JPG under 5 MB | Photo saved and confirmation shown | To be tested |
| 5 | Upload a PDF renamed with `.pdf` | Unsupported extension rejected | To be tested |
| 6 | Upload image over 5 MB | File skipped with size message | To be tested |
| 7 | Upload again using same name with different capitalization | Same normalized visitor record is reused | To be tested |
| 8 | Open `/display` after an upload | Uploaded photo appears in slideshow | To be tested |
| 9 | Upload several images | Accepted images rotate every seven seconds | To be tested |
| 10 | Open `/health` | JSON status is `ok` | To be tested |

## Automated tests
`tests/test_app.py` verifies the health route and basic input validation. These are smoke tests, not a substitute for the complete manual test plan.

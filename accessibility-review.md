# Accessibility review field guide

A practical first pass for open-source web maintainers. Use it to find and report barriers in real user journeys; it is not a conformance audit or proof that a site is accessible.

## Set up a review

Choose representative journeys and states: navigation, a form, an error and a dialog. Record the URL, date, commit or version, browser and OS versions, viewport and any assistive technology used. Use test data, not private information.

## Run the first pass

**Keyboard:** Set the mouse aside. Tab and Shift+Tab through each journey; check that focus is visible and the order makes sense. Operate controls and dialogs with the keyboard, and check that focus can leave each component. Record any trap or unreachable action.

**Content and forms:** Check meaningful page titles and headings, useful image alternatives, visible labels, and errors that explain what went wrong. Verify instructions do not rely on color alone. For media, check available captions or transcripts.

**Display and motion:** Zoom to 200% and check that information and controls remain usable. Measure text contrast with a checker rather than guessing. Check that moving or blinking content can be paused where needed. Use the W3C guidance below for details and exceptions.

## Report a barrier

File one issue per barrier. Include the page and build, environment, exact steps, expected and actual behavior, and the task a person could not complete. Attach a short, sanitized recording or screenshot if it helps. Never include passwords, tokens or personal data.

### Issue template

- Page / build:
- Environment (browser, OS, viewport, assistive technology):
- Task:
- Steps to reproduce:
- Expected behavior:
- Actual behavior:
- Evidence (sanitized):

## Follow up

Prioritize barriers that block essential tasks. After a fix, repeat the original journey and check nearby flows for regressions. Invite feedback from people with disabilities and compensate their time where possible. Record what was tested and what remains untested; do not turn a preliminary pass into a claim of compliance.

## Further reading

- [W3C WAI: Easy Checks - A First Review of Web Accessibility](https://www.w3.org/WAI/test-evaluate/preliminary/)

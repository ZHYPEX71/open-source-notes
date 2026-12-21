# Open Source Notes

Practical notes and a small tool for making useful, reviewable contributions to open-source projects.

## Check documentation links

`check_links.py` checks local file links and Markdown heading anchors. It uses only the Python standard library (Python 3.9 or newer), skips fenced code blocks and external URLs, and exits with status 1 when it finds a problem.

```sh
python check_links.py .
python -m unittest discover -p "test_*.py"
```

For documentation with pages generated during a build, skip those source paths:

```sh
python check_links.py . --exclude 'redirects/**' --exclude 'generated/**'
```

The checker deliberately does not request external URLs or parse every Markdown extension. Contributions that add a focused test and fix a real missed case are welcome.

## A contribution checklist

1. Pick a project you use. Review recent issues and pull requests for activity.
2. Read the README, contributing guide, code of conduct, and license. Follow the project's own process.
3. Look for a scoped issue, including labels such as `good first issue` or `help wanted`. Check for existing work first.
4. Reproduce the problem or verify the request. Record the environment, expected result, actual result, and a minimal reproduction.
5. Follow setup instructions and run relevant checks before and after a change. Keep it focused; update tests and docs where needed.
6. Describe the context, link the issue, explain the change, and list checks you ran. Be responsive and respectful during review.

Contributions can also be documentation, testing, triage, or a clear bug report. Each project has its own requirements.

## A useful bug report

Before reporting, search existing issues and confirm the problem on a supported version. Remove secrets and personal data from logs and examples.

Include a concise title, environment and version, minimal reproduction steps, expected and actual results, and relevant logs or screenshots. Say what you have already tried. If the project has an issue template, use it instead.

## A reviewable pull request

Keep one change per pull request. Explain the problem and approach, link the related issue, note compatibility or migration impact, and list the checks you ran (or explain why you could not run them). Respond to review feedback and update the description if the scope changes.

## Field guides

- [Accessibility review field guide](accessibility-review.md): a preliminary pass for finding and reporting barriers in web projects.

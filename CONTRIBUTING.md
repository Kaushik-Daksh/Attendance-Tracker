# Contributing to Attendance Tracker

First of all, thank you for taking an interest in **Attendance Tracker**!

Attendance Tracker is a Python-based attendance tracking application developed as a university group assignment. Although the project was originally created by a small group of students, we welcome suggestions, bug reports, and contributions from the wider developer community.

Whether you're fixing a bug, improving existing functionality, writing tests, or suggesting a new feature, your input is appreciated.

## 1. Before You Contribute

Before starting work:

- Check the existing [issues](https://github.com/Kaushik-Daksh/Attendance-Tracker/issues) to see whether the problem or feature has already been discussed.
- For significant changes or new features, open an issue first to discuss your proposal.
- For small bug fixes and documentation improvements, you can generally proceed directly, provided there isn't already an open issue covering the same work.
- Please avoid working on changes that conflict with ongoing discussions or pull requests.

## 2. Reporting Bugs

If you encounter a bug, please open an issue and include:

- A clear and descriptive title.
- A description of the problem.
- Steps to reproduce the issue.
- Expected behaviour and actual behaviour.
- Relevant error messages or screenshots, if applicable.
- Your Python version and operating system, where relevant.

Please check existing issues before reporting a new one.

## 3. Suggesting Features

Feature suggestions are welcome!

When proposing a feature, please explain:

- What the feature should do.
- Why it would be useful.
- How you envision it working.
- Whether it affects existing functionality.

This helps maintainers understand the proposal before implementation begins.

## 4. Making Code Contributions

We use a fork-based contribution workflow.

1. Fork this repository.
2. Clone your fork to your local machine.
3. Create a separate branch for your changes.
4. Make your changes, keeping them focused on one issue or improvement.
5. Test your changes.
6. Commit and push your branch to your fork.
7. Open a Pull Request against the original repository.

### Example workflow

```bash
git clone https://github.com/YOUR-USERNAME/Attendance-Tracker.git

cd Attendance-Tracker

git checkout -b feature/your-feature-name

# Make your changes

git add .
git commit -m "Add: brief description of changes"

git push origin feature/your-feature-name
```

Then open a Pull Request on GitHub.

Please do not submit changes directly to the main branch.

## 5. Code Guidelines

When contributing code, please keep the following in mind:

- Follow the existing Python coding style and naming conventions.
- Write readable, maintainable, and reasonably documented code.
- Avoid unnecessary changes to unrelated parts of the application.
- Preserve existing functionality unless a change is specifically intended.
- Handle invalid inputs and edge cases appropriately.
- Avoid introducing unnecessary dependencies.
- Keep the implementation consistent with the existing project structure.

### Testing

Testing is particularly important for this project because attendance calculations are central to its functionality.

- Test any functionality you modify.
- Include tests for new functionality wherever possible.
- Pay particular attention to attendance calculations, percentage thresholds, recovery calculations, and edge cases.
- Make sure existing functionality is not broken by your changes.

If you encounter an existing issue while testing, please mention it in your Pull Request rather than silently changing unrelated behaviour.

## 6. Commit Messages

Please use clear and descriptive commit messages.

Some suggested prefixes:

- `Add:` for new functionality.
- `Fix:` for bug fixes.
- `Update:` for improvements to existing functionality.
- `Refactor:` for code restructuring without intended behaviour changes.
- `Docs:` for documentation changes.
- `Test:` for adding or updating tests.

Examples:

```text
Add: CSV export functionality
Fix: attendance percentage calculation
Refactor: simplify attendance metrics
Docs: update installation instructions
Test: add attendance calculation tests
```

## 7. Pull Request Guidelines

When opening a Pull Request:

- Provide a descriptive title.
- Explain what you changed and why.
- Reference the related issue, if applicable, using `Closes #ISSUE_NUMBER`.
- Mention the tests you performed.
- Include screenshots where they help demonstrate a change.
- Clearly mention any known limitations or incomplete work.

Please keep Pull Requests focused and avoid combining multiple unrelated changes into a single PR.

All contributions are subject to review. Maintainers may request changes, suggest alternative implementations, or decline a contribution if it does not align with the project's direction.

## 8. Questions and Discussions

If you're unsure about something, feel free to open an issue to discuss it before starting implementation.

Constructive feedback, suggestions, and discussions are always welcome.

## 9. A Final Note

Attendance Tracker started as a university group assignment, but making the project publicly available also provides an opportunity to learn, improve, and collaborate with other developers.

Thank you for taking the time to explore the project and contribute!

**Happy coding!**
# GitHub in the Chat workflow

## Recommended setup

Use one private repository per client or project. Keep a separate public training repository for examples that can be shared freely. Use GitHub for source history and review. Use a hosting service for the URL that people open.

1. In ChatGPT, open Settings → Plugins and look for GitHub. Authorize the GitHub app for the repositories you want ChatGPT to read. Availability varies by account and workspace.
2. For writing code and opening pull requests, use Codex. On supported web or desktop accounts, choose Work in → Cloud, connect GitHub, and select the repository or a suitable environment. Review the permissions shown by GitHub.
3. Configure the project environment with its test command. For this lab, use `python3 -m unittest discover -s tests -v`. Keep secrets out of prompts and repository files.
4. Check the proposed diff and test results. Open a pull request and review it on GitHub. Merge only after the intended preview and checks are satisfactory.
5. Publish through GitHub Pages for this public demo, or through your chosen host for private client projects. Verify the URL and record the deployed commit.

The ChatGPT GitHub app is for reading and searching. Codex is the route for editing and pushing. Connecting the read app alone does not grant this chat write access.

Official setup references

- https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt
- https://learn.chatgpt.com/docs/cloud

## Prompt for a new prototype

Use in a Codex task with the intended repository selected.

> Work in the selected repository. First inspect the README, existing files and tests. Build [describe the prototype] for [audience]. Use [static HTML/CSS/JavaScript or the existing stack]. Keep the scope to [features]. Use synthetic data and no secrets. Create a feature branch, implement the smallest complete version, run the tests, and summarize changes and risks. Prepare a pull request for review. Do not merge or deploy to production. If the repository or hosting permissions are missing, report the exact blocker.

## Prompt for a preview deployment

> Publish the reviewed commit [SHA] to [approved staging target]. Confirm the target and access settings before deployment. Use the existing deployment process and keep a record of the previous release. Verify the URL, key interaction and expected access control. Report the URL, commit, checks and rollback method. Stop if the target is ambiguous or credentials are unavailable.

## Prompt for a code review

> Review pull request [URL] for functional errors, security issues, accessibility and deployment risk. Inspect the diff and relevant tests. List findings by severity with file and line references. If no issues are found, state what you verified and what remains untested. Do not change or merge the pull request.

## Practice sequence

| Session | Exercise | Pass condition |
| --- | --- | --- |
| 1 | Publish the public lab from main/docs | The Pages URL loads in a private window |
| 2 | Change the headline on a feature branch | A pull request shows only the intended diff |
| 3 | Add a second H1 and run the checks | The structure check fails, then passes after correction |
| 4 | Revert one merged change through a pull request | The previous headline returns after publication |
| 5 | Deploy a separate private test repository to a staging host | The deployed commit and access settings are verified |

## Agency hosting decisions

| Need | Suggested route |
| --- | --- |
| Public static demo | GitHub Pages with a public repository on GitHub Free |
| Private client source with a browser preview | Private GitHub repository plus a separate host such as cPanel |
| Confidential preview | Host-supported authentication and a private repository |
| WordPress project | Version custom theme and plugin code, use managed WordPress hosting for runtime, and manage database and media separately |
| Server application | Use a host that supports the required runtime and persistent services |

GitHub Pages serves static sites. A private repository does not automatically make its published site private. Confirm the plan and visibility settings before publishing.

For an agency sandbox, use a separate repository per project and map each one to an isolated path such as `https://sandbox.example.com/previews/project-name/`. Keep production credentials and directories separate. A subfolder is not an access control.

## Minimum controls

- Keep secrets in a secret store. Add local environment files to .gitignore before the first commit.
- Review diffs and test results before merging. Enable required checks and branch protection where the plan supports them.
- Use least-privilege credentials for deployment. Prefer short-lived federated credentials where the host supports them.
- Record the commit, preview URL, owner and previous release for each deployment.
- Protect confidential previews with authentication. Avoid putting real client data into public demos.
- Keep large design and video source assets in an asset store. Use Git LFS only when its storage and transfer limits fit the project.

## Rollback and incidents

For a simple single commit, create a branch from the current main and run `git revert COMMIT_SHA`. Open a pull request and merge the tested revert. For a merge commit, inspect its parents and follow the applicable revert procedure. Restore a known-good deployment directly when the host supports it. Verify the live URL after recovery.

If a secret was committed, revoke or rotate it immediately. Removing it from the latest version alone leaves it in history. Coordinate history cleanup after rotation.

## Measurement

Track time from request to preview, failed checks, deployment failures and time to restore. Keep the baseline for the first five projects and use it to decide where automation will save the most time.

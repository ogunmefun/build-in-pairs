# Connect Claude and Codex through GitHub

[Studio Four](README.md) · [Pick a project](SCORECARD.md) · [First team meeting](START_HERE.md)

**Connect both tools to the same GitHub repository.** One tool can draft a change and the other can review it. They share the files you push to GitHub. In this workflow, each chat stays separate, so give the reviewer the pull request link and exact commit.

**First goal** · Have Claude propose one small change, then have Codex identify that exact change without being told the answer. A teammate decides whether to merge.

## 1. Set up the team repository

1. One teammate [creates a repository](https://github.com/new) for the product. Start private with a README and invite the other three teammates through the repository’s collaborator settings. Leave Studio Four as your reference guide.
2. Copy the repository address and the latest commit ID from GitHub. The ID, also called a SHA, identifies one exact version.
3. Decide who operates each tool. Everyone uses their own credentials. Check existing plan access and usage limits before spending money. If only one assistant is available, another teammate can do the review manually.

| Teammate | First handoff |
|---|---|
| A | Write an issue describing one change and how to check it |
| B | Use Claude to prepare the change on a separate branch |
| C | Use Codex to review the proposed change independently |
| D | Check the result personally and decide whether to merge |

Rotate next time. Keep customer data, credentials and private chats out of issues, examples and prompts.

## 2. Connect Claude Code

1. Sign in at [Claude Code](https://claude.ai/code). Follow the GitHub connection prompt and check which account you are authorizing.
2. For a private repository, install the [Claude GitHub App](https://github.com/apps/claude/installations/new) on the account or organization that owns the project. Select only the project repository. An organization owner may have to approve it.
3. Select your repository and the default cloud environment if available. Start a session on the default branch for the read-only check below.

[Anthropic’s cloud setup instructions](https://code.claude.com/docs/en/web-quickstart)

## 3. Connect Codex

1. Sign in to [ChatGPT](https://chatgpt.com). Start a task and choose **Work in → Cloud**.
2. Select an existing environment with access to the project or create one. Connect GitHub when prompted and select the same owner and repository as in step 2.
3. If creating an environment, review the setup commands, access and network settings before selecting **Publish**. This publishes the environment configuration. Keep access limited to the intended users.

[Codex Cloud quickstart](https://learn.chatgpt.com/docs/cloud) · [Environment setup](https://learn.chatgpt.com/docs/environments/cloud-environments)

## 4. Check both connections

Paste this into each tool separately. Replace OWNER/REPO with your project name.

> Open OWNER/REPO on its default branch. Report the repository name, branch, full commit SHA and first heading in README.md. If you cannot access it, explain what is missing. Do not change files or settings.

Compare both answers with GitHub. If they disagree, check the repository owner, branch and commit before assigning work. Matching results confirm read access to the same version. The next exercise checks the handoff.

## 5. Try your first pull request

**Send to Claude**

> Create a branch called onboarding/first-handoff. Add only a section called “Running the demo” to README.md. Describe the first step a teammate should take. If the project has no runnable demo, say so without inventing a command. Show the diff and stop before merging.

Inspect the change. Push the branch and open a pull request using the session controls or GitHub. Copy its link and latest commit SHA. A local edit that hasn’t been pushed won’t be visible to the other person.

**Send to Codex** with the real link and SHA

> Review [PR link] at [SHA] against its base branch. Confirm the exact revision first. Identify the changed section, check whether every instruction is supported by the repository, and report any problems with file and line references. If you cannot read this revision, stop and say so. Do not edit, merge or deploy.

If the PR link is inaccessible, select the pushed branch in a fresh task and supply the base and head SHAs. If Codex GitHub review is configured, you can also comment `@codex review` on the pull request. See [GitHub review setup](https://learn.chatgpt.com/docs/third-party/github).

**Finish together** · A teammate opens **Files changed**, checks the new instructions and confirms the reviewed SHA is still current. If someone pushed another fix, repeat the review on the new SHA. Only a human merges. Swap Claude and Codex for the next task.

## If something gets stuck

| Symptom | First thing to check |
|---|---|
| Repository missing | Confirm the invitation was accepted and the correct GitHub account granted that specific app access |
| Reviewer sees old files | Push the branch, confirm the latest SHA on GitHub and start a fresh task on that revision |
| Both tools edited the same file | Pause edits, choose one author and give the other a read-only review task |
| A tool requests broader permissions | Stop and ask the repository owner to review the request. Never paste an access token into chat |

For regular work, put the shared rules in [CONTRIBUTING.md](CONTRIBUTING.md) in your own repository and explicitly ask both tools to read it. Record the issue, branch, SHA, checks run and unresolved questions in each pull request.

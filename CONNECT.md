# Connect Claude and Codex through GitHub

[Studio Four](README.md) · [Pick a project](SCORECARD.md) · [First team meeting](START_HERE.md)

**Connect both tools to the same GitHub repository.** One tool can draft a change and the other can review it. They share the files you push to GitHub. In this workflow, each chat stays separate, so give the reviewer the pull request link and exact commit.

**First goal** · Have Claude propose one small change, then have Codex identify that exact change without being told the answer. A teammate decides whether to merge.

## New to GitHub? Start here

**Never used GitHub? That's fine.** Everything below works in a web browser, with no command line and nothing to install. Do this section once, on your own, before the team handoff. It takes about 30 minutes.

### The words you'll see

| Word | What it means |
|---|---|
| **Repository** (repo) | A project folder on GitHub that remembers every version of every file. This guide is one. |
| **Commit** | One saved change, with a short note saying what changed. You can always go back to it. |
| **SHA** | The ID of a commit, such as `bc4f9ae`. It points to one exact version. |
| **Branch** | Your own copy of the project to try a change on. `main` is the real version everyone uses. |
| **Pull request** (PR) | A request to move your branch's changes into `main`. Teammates read it and comment before anyone merges. |
| **Merge** | Accept a pull request. Its changes become part of `main`. |
| **Issue** | A to-do item or a bug report, with a number like #12. |
| **Push** | Send commits from your computer up to GitHub. In the browser, this happens for you. |

**The one rule:** nobody changes `main` directly. Every change goes on a branch, through a pull request and past one other person.

### 1. Make your account safe

1. [Sign up](https://github.com/signup) with your own email. Never share an account.
2. Turn on two-factor sign-in under **Settings → Password and authentication**. Save the recovery codes somewhere private.
3. Send your username to whoever owns the team repository. Accept the invitation from your email or [your notifications](https://github.com/notifications). Until you accept, the repository won't show up for you.

### 2. Find your way around a repository

Open the team repository and look at the tabs along the top:

- **Code** · the files. Click any file to read it. The branch menu at the top left shows which branch you're looking at.
- **Issues** · the team's to-do list.
- **Pull requests** · changes waiting for review.

The line above the file list shows the latest commit and its SHA. Click the clock icon labeled **Commits** to see every change ever made, who made it and when.

### 3. Make your first change in the browser

Practice on a small typo or one new sentence in the README.

1. Open the file and click the pencil icon, **Edit this file**.
2. Make your change. Click **Preview** to see how it will look.
3. Click **Commit changes…** and write a short message saying what you changed, such as `Fix a typo in the README`.
4. Choose **Create a new branch for this commit and start a pull request**. Give the branch a short name, such as `fix-readme-typo`. Click **Propose changes**.
5. On the next page, explain what changed and how to check it. The team's template asks these questions for you. Click **Create pull request**.

**Your change is now waiting, not live.** `main` stays the same until someone merges it.

### 4. Review a teammate's pull request

1. Open **Pull requests** and pick the one assigned to you.
2. Open **Files changed**. Red lines were removed and green lines were added.
3. Click **+** next to a line to leave a comment there. Ask a question rather than guess.
4. Click **Review changes** and choose **Approve**, **Comment** or **Request changes**.

Check one thing that works, one thing that could break and anything that surprises you.

### 5. Merge, then tidy up

Once a reviewer approves, the person named in the issue clicks **Merge pull request**, then **Confirm merge**, then **Delete branch**. Deleting the branch is safe, because the changes are now in `main`.

**If you merged something wrong,** don't panic and don't try to fix it in `main`. Open the merged pull request and click **Revert**. That makes a new pull request that undoes it.

### 6. Track work with issues

Open **Issues → New issue** and choose **Project task**. Fill in the problem, the owner, the reviewer and how to check it's done. When you open the pull request, write `Closes #12`, using your issue's number. The issue closes when the pull request is merged.

### When you're ready for more

[GitHub Desktop](https://desktop.github.com) lets you work on files on your own computer and push them, still without the command line. Use it once your changes cover more than one or two files. GitHub's free [Skills courses](https://skills.github.com) are short practice exercises if you want more.

**Never commit** passwords, access keys, customer names or anything private. Commits are hard to remove for good, especially in a public repository like this one. If it happens, tell the repository owner straight away.

## 1. Set up the team repository

1. One teammate [creates a repository](https://github.com/new) for the product. Start private with a README and invite the rest of your team through the repository’s collaborator settings. Leave Studio Four as your reference guide.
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

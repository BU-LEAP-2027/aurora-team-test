# How to work on your project

- **Part 1:** set up your team. You do this once, together, on one laptop.
- **Part 2:** get the code. Everyone does this once.
- **Part 3:** finish a card. You do this again and again, all day.

## What is in this repo

| File | What it's for |
|---|---|
| `README.md` | Your project, and a list of card ideas |
| `parts/` | **You work here.** One file for each card |
| `style.css` | How the page looks |
| `test_parts.py` | Your tests |
| `page.py` | Puts all the parts together |
| `data.py` | Gets the information. It's finished |
| `make_page.py` | Saves the page on your laptop, so you can look at it |
| `lambda_function.py` | For the cloud. You don't need to change it |

## Part 1: set up your team

One person clicks, and everyone watches.

### 1. Make your team's repo

Open your project's page on GitHub. Click **Use this template**, then **Create a new repository**.

<!-- SCREENSHOT 01: the project's page, with the "Use this template" menu open -->

- **Owner:** `BU-LEAP-2027`. Don't choose your own account, or your page can't go online.
- **Repository name:** the name your team got from the lecturer, for example `aurora-team-1`. Spell it exactly like that.
- **Public**

Then click **Create repository**.

<!-- SCREENSHOT 02: the form, filled in -->

### 2. Invite your teammates

In your new repo, click **Settings**, then **Collaborators & teams** on the left. Click **Add people**, type a teammate's GitHub username, and choose the **Write** role. Do this for everyone.

<!-- SCREENSHOT 03: where Settings, "Collaborators & teams" and "Add people" are -->

<!-- SCREENSHOT 04: the window with a person chosen and the Write role selected -->

Teammates: if you get an email or a notification from GitHub, accept the invitation.

### 3. Check that the tests are green

Click **Actions**. GitHub already ran the tests of your new repo. A green tick means that everything works. A yellow dot means wait.

<!-- SCREENSHOT 05: the Actions page with a green tick -->

### 4. Protect `main`

`main` is the version that everybody sees. This rule makes sure that nobody breaks it by accident: every change needs green tests, and one teammate who read it.

1. Click **Settings**, then **Rulesets** on the left. Click **New ruleset**, then **New branch ruleset**.
2. **Ruleset name:** `protect main`. **Enforcement status:** **Active**.
3. Under **Target branches**, click **Add target**, then **Include default branch**.
4. Tick **Require a pull request before merging**, and set **Required approvals** to **1**.
5. Tick **Require status checks to pass**. Click **Add checks**, type `test`, and choose it.
6. Click **Create** at the bottom.

<!-- SCREENSHOT 06: the "New branch ruleset" button -->

<!-- SCREENSHOT 07: the name, the Active status and the target branch -->

<!-- SCREENSHOT 08: the two ticked rules, with 1 approval and the "test" check -->

### 5. Make your Kanban board

1. In your repo, click **Projects**, then **New project**. Choose **Board**, and name it after your team.
2. You get three columns: **Todo**, **In Progress** and **Done**.
3. If your teammates can't change the board: open it, click the three dots at the top right, then **Settings**, then **Manage access**, and invite them with the **Write** role.

<!-- SCREENSHOT 09: making a new project, with Board chosen -->

<!-- SCREENSHOT 10: the empty board with its three columns -->

### 6. Fill your board

Read the card ideas in `README.md` together. Choose the ones you like, and add your own.

1. At the bottom of **Todo**, click **Add item**. Type what the card is, for example `Show the speed`, and press Enter.
2. Click the card, and write when it's done. For example: "The page shows the speed in km/h."
3. Everyone takes **one** card: open it, put your name under **Assignees**, and move it to **In Progress**.

<!-- SCREENSHOT 11: a card that is open, with its "done when" text and the Assignees box -->

<!-- SCREENSHOT 12: the board with a few cards in Todo and one In Progress -->

A good card takes less than half an hour. If it's bigger, cut it into two.

## Part 2: get the code

Everyone does this on their own laptop.

1. On your team's page on GitHub, click the green **Code** button, and copy the address.
2. In PyCharm: **File -> New -> Project from Version Control**. Paste the address, and click **Clone**.
3. If PyCharm offers to create an environment, say yes.
4. Right-click `make_page.py` and choose **Run**. Then open `page.html` in your browser. You should see your project's page.

<!-- SCREENSHOT 13: the Code button and the address -->

<!-- SCREENSHOT 14: the Clone window in PyCharm, with the address pasted -->

## Part 3: finish a card

### 1. Get the newest code

Your teammates are changing the code too. In PyCharm, switch to `main`: click the branch name at the top, choose `main`, then **Checkout**. Then choose **Git -> Pull**.

### 2. Make a branch

Click the branch name at the top again, then **New Branch**. Name it after your card, for example `speed`. A branch is your own copy, and you can't break anything for the others.

<!-- SCREENSHOT 15: the branch menu at the top of PyCharm, with "New Branch" -->

### 3. Do your card

Change your file, for example `parts/speed.py`. Run `make_page.py`, and look at the page. Not happy? Change it again.

### 4. Commit and push

Choose **Git -> Commit**. Tick your file, write what you did, and click **Commit and Push**.

<!-- SCREENSHOT 16: the Commit window with one file ticked and a message -->

### 5. Open a pull request

A pull request asks your team: can my branch go into `main`? Open your repo on GitHub. Click **Compare & pull request** in the yellow bar, write one sentence about your change, and click **Create pull request**.

<!-- SCREENSHOT 17: the yellow bar with "Compare & pull request" -->

<!-- SCREENSHOT 18: the pull request form, filled in -->

### 6. A teammate reads it

Ask someone. They open the pull request and click **Files changed**. Red lines are old, and green lines are new. If they understand it and like it, they click the green review button at the top right, choose **Approve**, and submit.

You can't approve your own pull request.

<!-- SCREENSHOT 19: the "Files changed" page, with the review button visible -->

### 7. Merge it

When the tests are green and a teammate approved it, click **Merge pull request**, then **Confirm merge**. After a minute or two, your page is updated. The address is in **Actions**: click the newest run, and look at the summary.

<!-- SCREENSHOT 20: the bottom of the pull request, with green tests and the merge button -->

### 8. Move your card

Drag it to **Done**. Tell your team, and take the next card.

## When something goes wrong

| What you see | What to do |
|---|---|
| **This branch has conflicts** | You and a teammate changed the same line. Raise your hand the first time, and we solve it together |
| A red cross next to the tests | Click it, and find the line that starts with `E`. Fix it, then commit and push again. The pull request updates itself |
| GitHub refuses your push to `main` | That's the rule from Part 1. Make a branch, and commit there |
| Your page doesn't change online | Look in **Actions**. A yellow dot means wait, and a red cross means nothing went online |

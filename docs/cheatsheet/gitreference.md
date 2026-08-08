# Lesson 9 - Git & GitHub for AI Engineers

---

# Objective

Learn Git well enough to confidently work on production software and collaborate with other engineers.

This lesson focuses on understanding Git's mental model rather than memorizing commands.

---

# Table of Contents

1. Why Git Exists
2. The Three Git Areas
3. Basic Workflow
4. Branches
5. Merge
6. Merge Conflicts
7. Rebase
8. Stash
9. Restore
10. Reset
11. Revert
12. Reflog
13. Professional GitHub Workflow
14. Command Cheat Sheet
15. Best Practices
16. Common Mistakes

---

# 1. Why Git Exists

Git solves four problems:

- Version history
- Safe experimentation
- Team collaboration
- Recovery from mistakes

Never think of Git as a backup tool.

Think of Git as a **version database**.

---

# 2. The Three Git Areas

Everything in Git becomes easy once you understand these three locations.

```
                git add
Working -----------------> Staging

              git commit
Staging -----------------> Repository
```

### Working Directory

The files you're editing.

### Staging Area

Files selected for the next commit.

### Repository

Permanent commit history.

Almost every Git command simply moves files between these three places.

---

# 3. Basic Workflow

```
Edit Files

↓

git status

↓

git add .

↓

git commit -m "Meaningful message"

↓

git push
```

---

# Frequently Used Commands

Check status

```bash
git status
```

Commit history

```bash
git log --oneline
```

Graph

```bash
git log --oneline --graph --decorate --all
```

---

# 4. Branches

Create branch

```bash
git switch -c feature/login
```

Switch branch

```bash
git switch master
```

View branches

```bash
git branch
```

Detailed branches

```bash
git branch -vv
```

All branches

```bash
git branch -a
```

Delete merged branch

```bash
git branch -d feature/login
```

Force delete

```bash
git branch -D feature/login
```

Delete remote branch

```bash
git push origin --delete feature/login
```

---

# 5. Merge

Merge another branch

```bash
git merge feature/login
```

Two possibilities

## Fast Forward

```
A ---- B ---- C
```

Branch pointer moves.

No merge commit.

---

## True Merge

```
      feature

      /

A----B

      \

       master
```

Creates a merge commit.

---

# 6. Merge Conflicts

Occurs when two branches modify the same part of the same file.

Conflict markers

```text
<<<<<<< HEAD

Current branch

=======

Incoming branch

>>>>>>> feature
```

Resolve

```bash
git add README.md

git commit
```

Abort merge

```bash
git merge --abort
```

---

# 7. Rebase

Mental Model

Instead of joining histories...

Git replays your commits on top of another branch.

```
feature

↓

Replay commits

↓

master
```

Command

```bash
git rebase master
```

Continue

```bash
git rebase --continue
```

Abort

```bash
git rebase --abort
```

Use rebase before opening Pull Requests if your team's workflow requires a clean linear history.

---

# 8. Git Stash

Mental Model

Temporary drawer.

Store unfinished work.

Save

```bash
git stash
```

Save with message

```bash
git stash push -m "API Work"
```

List

```bash
git stash list
```

Apply

```bash
git stash apply
```

Apply and remove

```bash
git stash pop
```

Delete

```bash
git stash drop stash@{0}
```

Clear

```bash
git stash clear
```

---

# 9. Git Restore

Mental Model

Undo local changes.

Restore file

```bash
git restore README.md
```

Unstage file

```bash
git restore --staged README.md
```

Completely discard changes

```bash
git restore --staged README.md

git restore README.md
```

Restore never changes commit history.

---

# 10. Git Reset

Mental Model

Reset moves the branch pointer.

There are two independent questions.

## Question 1

Where should HEAD move?

```
HEAD

HEAD~1

HEAD~2

Commit Hash
```

## Question 2

What happens to the code?

```
--soft

--mixed

--hard
```

---

## Soft

```bash
git reset --soft HEAD~1
```

Removes

✔ Commit

Keeps

✔ Staging

✔ Working Directory

---

## Mixed (Default)

```bash
git reset HEAD~1
```

or

```bash
git reset --mixed HEAD~1
```

Removes

✔ Commit

✔ Staging

Keeps

✔ Working Directory

---

## Hard

```bash
git reset --hard HEAD~1
```

Removes

✔ Commit

✔ Staging

✔ Working Directory

---

### Comparison

| Mode | Commit | Staging | Working |
|-------|---------|---------|---------|
| Soft | Remove | Keep | Keep |
| Mixed | Remove | Remove | Keep |
| Hard | Remove | Remove | Remove |

---

# Common Reset Mistake

Incorrect

```bash
git reset HEAD~1

git reset HEAD~1
```

This moves HEAD twice.

Correct

```bash
git reset --soft HEAD~1

git reset HEAD
```

The second command only unstages.

HEAD does not move again.

---

# 11. Git Revert

Mental Model

Reset rewrites history.

Revert records history.

```
A----B----C

↓

git revert C

↓

A----B----C----D
```

D undoes C.

Command

```bash
git revert HEAD
```

Use revert when the commit has already been pushed or shared.

---

# Reset vs Revert

Private branch

↓

Reset

Shared branch

↓

Revert

---

# 12. Git Reflog

Mental Model

Git's time machine.

Shows where HEAD has pointed.

View

```bash
git reflog
```

Recover lost work

Safest approach

```bash
git switch -c recovery abc1234
```

Alternative

```bash
git reset --hard abc1234
```

Use reflog after:

- accidental reset
- deleted branch
- bad rebase
- lost commits

---

# 13. Professional GitHub Workflow

```
master

↓

git switch -c feature/new-feature

↓

Small commits

↓

Push branch

↓

Open Pull Request

↓

Code Review

↓

Merge

↓

Delete branch

↓

Switch master

↓

git pull
```

Avoid committing directly to master.

---

# 14. Git Cheat Sheet

```bash
git status

git add .

git commit -m ""

git push

git pull

git fetch

git switch

git switch -c

git branch

git branch -vv

git branch -a

git log --oneline

git log --oneline --graph --decorate --all

git merge

git merge --abort

git rebase

git rebase --continue

git rebase --abort

git stash

git stash pop

git stash list

git restore

git restore --staged

git reset

git reset --soft

git reset --hard

git revert

git reflog
```

---

# 15. Best Practices

✔ Commit often

✔ Use meaningful commit messages

✔ Use feature branches

✔ Open Pull Requests

✔ Pull latest master before starting work

✔ Use stash only temporarily

✔ Use revert after pushing

✔ Use reset before pushing

✔ Check git status frequently

---

# 16. Common Mistakes

❌ Working directly on master

❌ Huge commits

❌ Force pushing shared branches

❌ Using stash as permanent storage

❌ Using reset on shared branches

❌ Forgetting git status

❌ Using HEAD~1 repeatedly without realizing HEAD has already moved

---

# Lesson Summary

After this lesson you should understand:

✅ Working Directory

✅ Staging Area

✅ Repository

✅ Branches

✅ Merge

✅ Merge Conflicts

✅ Rebase

✅ Stash

✅ Restore

✅ Reset

✅ Revert

✅ Reflog

✅ Professional GitHub Workflow

Git is not a collection of commands.

Git is a system that moves code between three locations while maintaining version history.
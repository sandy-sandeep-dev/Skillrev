# SkillRev Internship - Day 4
# Topic - Branch Merging, Merge Conflicts and Pull Request Workflow
# Day & Date - Thursday & 17-Dec-2026

LEARNING OBJECTIVES:

Understand branch merging.
Learn how to identify and resolve merge conflicts.
Understand Pull Requests.
Learn the collaborative GitHub workflow.


TASKS:

Understand the purpose of merging branches.
Learn how to merge a feature branch into the main branch.
Understand what merge conflicts are.
Practise identifying and resolving a merge conflict.
Understand the purpose of Pull Requests.
Learn how to create a Pull Request on GitHub.
Understand code review and approval.


PRACTICAL EXERCISE:

Create a feature branch.
Make changes to the project.
Push the feature branch to GitHub.
Open a Pull Request.
Review the changes.
Practise resolving a merge conflict.
Merge the feature branch after review.


COMMANDS TO PRACTISE:

git merge
git diff
git log
git switch
git push


DELIVERABLES:

Evidence of branch merging.
Screenshot of merge conflict resolution.
Pull Request URL.
Updated GitHub repository.


# My work on this day

## 1. Deliverables - 

The screenshots of branch merging, merge conflict and it's resolution in different platforms and all are available in screenshots of Day-4 folder in Git.Pull request url is pasted below. Updated github repository link will be sent in slack batch-2 internship group.

PR url - https://github.com/sandy-sandeep-dev/Skillrev/pull/1

## 2. Git and Github Notes -

### 2.1 Practiced commands and brief description

1. git merge - It combines changes from one branches to another branch.
2. git diff - It shows the differences between files or commits.
3. git log - Displays all the commits in local.
4. git switch - Used to switch between branches.
5. git push - To upload all the committed changes from local to remote repos.

### 2.2 Branch Merging, Merge Conflicts and Pull Request Workflow 

1. Branch Merging -

The process of combining changes from one branch to another branch.
It is used to combine the work done by different developers.
And because of this we can present and maintain one single main branch where all the tasks and projects will be available without any error or needed changes.

2. Merge Conflicts - 

The merge conflict occurs when git cannot automatically combine changes from one branch to other branches because the same part of file will be modified by different developers at same time.

How to identify the conflict 

- Two branches modify the same lines differently.
- One branch modifies a file while another deletes it.
- Git cannot decide which changes should be kept.

How to resolve the conflict 

1. Identify the conflicted file using git status.
2. Open the file and review the conflicting changes.
3. Decide which changes to keep or combine.
4. Remove the conflict markers.
5. Stage the resolved file using git add.
6. Complete the merge using git commit.

 Conflict markers (This is how merge conflict error shows)

<<<<<<< HEAD
Changes from the current branch
=======
Changes from the other branch
>>>>>>> branch-name


3. Pull Request -

It is a process which developers create changes in different branches, psuh them to github, request reviews and merge approved changes into the main branch.

Steps in Pull Request Workflow:
1. Create a Branch: Create a new feature branch to work on changes without affecting the main branch.
2. Make Changes: Add or modify project files in the feature branch.
3. Commit Changes: Save the changes using git add and git commit.
4. Push Branch: Upload the feature branch to GitHub using git push.
5. Create Pull Request: Open a Pull Request on GitHub to request merging changes into the main branch.
6. Code Review: Review the proposed changes and provide feedback or suggestions.
7. Resolve Conflicts: Fix any merge conflicts if they occur.
8. Merge Pull Request: Merge the approved changes into the main branch.
9. Update Local Repository: Pull the latest changes from GitHub to keep the local repository updated.


## 3. Updated Git Main README

Yesterday, I updated the main SkillRev internship README file to correct mismatched information. Today, I am modifying the Git README file to ensure it is consistent with the updated main README.


# Connect with Me

GitHub:
[sandy-sandeep-dev]: https://github.com/sandy-sandeep-dev


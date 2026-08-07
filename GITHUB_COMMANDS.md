
# 🚀 Git & GitHub Complete Commands Cheat Sheet

### Author: Raj Patil

---

# 1. Check Git Installation

```bash
git --version
```

---

# 2. Configure Git (One Time Setup)

```bash
git config --global user.name "Raj Patil"
git config --global user.email "your_email@gmail.com"
```

Check configuration:

```bash
git config --list
```

---

# 3. Create/Open Project Folder

```bash
cd "E:\1_NIT_Projects\ML"
```

Check current directory:

```bash
pwd
```

---

# 4. Initialize Git Repository

```bash
git init
```

---

# 5. Check Repository Status

```bash
git status
```

---

# 6. Add All Files

```bash
git add .
```

Add a single file:

```bash
git add filename.py
```

---

# 7. Commit Files

```bash
git commit -m "Initial commit"
```

Example:

```bash
git commit -m "Added Machine Learning projects"
```

---

# 8. Create Main Branch

```bash
git branch -M main
```

---

# 9. Connect GitHub Repository

```bash
git remote add origin https://github.com/USERNAME/REPOSITORY.git
```

Example:

```bash
git remote add origin https://github.com/rajpatil1390/Machine-Learning.git
```

Check remote:

```bash
git remote -v
```

---

# 10. Push Project to GitHub

First time:

```bash
git push -u origin main
```

After first push:

```bash
git push
```

---

# 11. Pull Latest Changes

```bash
git pull
```

Or:

```bash
git pull origin main
```

---

# 12. Update Existing Project

```bash
git add .

git commit -m "Updated project"

git push
```

---

# 13. Clone Existing Repository

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
```

Example:

```bash
git clone https://github.com/rajpatil1390/Machine-Learning.git
```

---

# 14. Check Branches

```bash
git branch
```

All branches:

```bash
git branch -a
```

---

# 15. Create New Branch

```bash
git checkout -b feature_branch
```

---

# 16. Switch Branch

```bash
git checkout main
```

---

# 17. Merge Branch

```bash
git merge feature_branch
```

---

# 18. View Commit History

```bash
git log
```

Short:

```bash
git log --oneline
```

---

# 19. Remove File From Git

```bash
git rm filename
```

---

# 20. Remove Git Repository

Windows PowerShell:

```powershell
Remove-Item -Recurse -Force .git
```

CMD:

```cmd
rmdir /s /q .git
```

---

# 21. Remove Remote Repository Link

```bash
git remote remove origin
```

---

# 22. Add New Remote Repository

```bash
git remote add origin https://github.com/USERNAME/REPO.git
```

---

# 23. Force Push

```bash
git push -u origin main --force
```

---

# 24. Fix Push Rejected Error

```bash
git pull origin main --allow-unrelated-histories

git push origin main
```

---

# 25. Ignore Files

Create:

```bash
.gitignore
```

Example:

```text
venv/
__pycache__/
.env
*.pkl
.ipynb_checkpoints/
```

---

# 26. Create Requirements File

```bash
pip freeze > requirements.txt
```

Install:

```bash
pip install -r requirements.txt
```

---

# 27. GitHub Workflow (Daily Use)

```bash
cd project_folder

git status

git add .

git commit -m "Updated project"

git push
```

---

# 28. First Time GitHub Upload Workflow

```bash
cd project_folder

git init

git add .

git commit -m "Initial commit"

git branch -M main

git remote add origin https://github.com/USERNAME/REPOSITORY.git

git push -u origin main
```

---

# 29. Useful VS Code Shortcuts

Open Terminal:

```
Ctrl + `
```

Source Control:

```
Ctrl + Shift + G
```

Command Palette:

```
Ctrl + Shift + P
```

---

# 30. Check GitHub Authentication

```bash
git config --global credential.helper manager
```

---

# Quick Commands (Most Used)

```bash
git status

git add .

git commit -m "message"

git push

git pull

git clone URL

git branch

git log --oneline
```

---

# GitHub Profile

https://github.com/rajpatil1390

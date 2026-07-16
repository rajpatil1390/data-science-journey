# Git Cheat Sheet for Machine Learning Projects

## Initial Setup (Run Only Once)

``` powershell
git config --global user.name "Bhavesh Patil"
git config --global user.email "YOUR_GITHUB_EMAIL@gmail.com"
git config --global --list
git --version
```

------------------------------------------------------------------------

## Push a New Project to GitHub

Repository:

``` text
https://github.com/bp5516229-bhavesh/Machine-Learning-.git
```

``` powershell
cd D:\Nit_Projects\ML

git init

git add .

git commit -m "Initial Machine Learning Projects"

git branch -M main

git remote add origin https://github.com/bp5516229-bhavesh/Machine-Learning-.git

git push -u origin main
```

If the remote already exists:

``` powershell
git remote remove origin
git remote add origin https://github.com/bp5516229-bhavesh/Machine-Learning-.git
```

------------------------------------------------------------------------

## Daily Workflow

``` powershell
cd D:\Nit_Projects\ML

git status

git add .

git commit -m "Describe your changes"

git push
```

------------------------------------------------------------------------

## Useful Commands

### Check Version

``` powershell
git --version
```

### Check Status

``` powershell
git status
```

### Check Config

``` powershell
git config --global --list
```

### View Commit History

``` powershell
git log --oneline
```

### Check Branch

``` powershell
git branch
```

### Check Remote

``` powershell
git remote -v
```

### Pull Latest Changes

``` powershell
git pull
```

### Push Changes

``` powershell
git push
```

### Clone Repository

``` powershell
git clone https://github.com/username/repository.git
```

### Create Branch

``` powershell
git checkout -b new-branch
```

### Switch Branch

``` powershell
git checkout main
```

### Merge Branch

``` powershell
git merge new-branch
```

### Delete Branch

``` powershell
git branch -d new-branch
```

### Remove Git Tracking

``` powershell
rmdir /s /q .git
```

------------------------------------------------------------------------

## Common Errors

### Git Not Recognized

Add to PATH:

``` text
C:\Program Files\Git\cmd
```

Restart PowerShell.

### Author Identity Unknown

``` powershell
git config --global user.name "Bhavesh Patil"
git config --global user.email "YOUR_GITHUB_EMAIL@gmail.com"
```

------------------------------------------------------------------------

Happy Coding!

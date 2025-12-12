# Git Configuration Guide

This guide helps you configure Git with your GitHub account for this project.

## Initial Git Setup

### 1. Configure Your Git Identity

Set your global Git configuration (one-time setup):

```bash
git config --global user.name "Salman Tarsoo"
git config --global user.email "salman.tarsoo@gmail.com"
```

**Verify configuration:**
```bash
git config --global --list
```

### 2. Clone the Repository

```bash
git clone https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification.git
cd CIFAR-10-Image-Classification
```

### 3. Basic Git Workflow

#### Make changes and commit:
```bash
# Check status
git status

# Add files
git add .                          # Add all changes
git add filename.py                # Add specific file

# Commit
git commit -m "Your commit message"

# Push to GitHub
git push origin main
```

#### Create a branch for features:
```bash
# Create and switch to new branch
git checkout -b feature/your-feature-name

# Make changes and commit
git add .
git commit -m "Add: description of feature"

# Push branch
git push origin feature/your-feature-name

# Create pull request on GitHub website
```

## Common Git Commands

```bash
# View commit history
git log

# View recent changes
git diff

# Undo changes in working directory
git checkout -- filename

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Stash changes temporarily
git stash
git stash pop

# Merge branch
git merge feature/branch-name

# Delete local branch
git branch -d feature/branch-name

# Delete remote branch
git push origin --delete feature/branch-name
```

## Authentication

### Using SSH (Recommended)

1. **Generate SSH key (if you don't have one):**
```bash
ssh-keygen -t ed25519 -C "salman.tarsoo@gmail.com"
```

2. **Add to SSH agent:**
```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

3. **Add public key to GitHub:**
   - Copy: `cat ~/.ssh/id_ed25519.pub`
   - Go to GitHub Settings → SSH and GPG keys
   - Click "New SSH key" and paste

4. **Test connection:**
```bash
ssh -T git@github.com
```

### Using HTTPS with Personal Access Token

1. **Generate token on GitHub:**
   - Settings → Developer settings → Personal access tokens
   - Click "Generate new token"
   - Select scopes: `repo`, `write:repo_hook`
   - Copy the token

2. **Use token for authentication:**
```bash
git clone https://github.com/salmantarsoo-pixel/CIFAR-10-Image-Classification.git
# When prompted, use token as password
```

3. **Store credentials (optional):**
```bash
git config --global credential.helper store
# Next push/pull will prompt for credentials, then cache them
```

## Jupyter Notebook Tips

### Before Committing Notebooks

Clear output to keep file sizes small:

```bash
# Clear all notebook outputs
jupyter nbconvert --to notebook --clear-output --inplace *.ipynb

# Or use VS Code: Command Palette → Clear All Outputs
```

### .gitignore Settings

The `.gitignore` file already excludes:
- `__pycache__/` - Python cache files
- `.ipynb_checkpoints/` - Jupyter checkpoints
- `venv/` - Virtual environment
- `*.pt` and `*.pth` - Model weights
- `data/` - Downloaded datasets
- `outputs/` - Generated results

## Workflow Example

```bash
# 1. Create feature branch
git checkout -b feature/add-new-architecture

# 2. Make changes to notebook
# Edit: Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb

# 3. Clear outputs
jupyter nbconvert --to notebook --clear-output --inplace "Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb"

# 4. Stage changes
git add "Image Classification with PyTorch - CIFAR-10 Dataset - Sequential vs CNN.ipynb"

# 5. Commit
git commit -m "Add: New CNN architecture with improved performance"

# 6. Push
git push origin feature/add-new-architecture

# 7. Create Pull Request on GitHub
```

## Troubleshooting

### "fatal: not a git repository"
```bash
# Initialize git in directory
git init
```

### "fatal: refusing to merge unrelated histories"
```bash
git pull origin main --allow-unrelated-histories
```

### "permission denied (publickey)"
- Check SSH key is added to GitHub
- Or use HTTPS with personal access token

### Large files causing issues
```bash
# Check largest files
git ls-files -z | xargs -0 du -b | sort -rn | head -20
```

## Resources

- [GitHub Guides](https://guides.github.com/)
- [Git Documentation](https://git-scm.com/doc)
- [GitHub SSH Setup](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
- [GitHub Personal Access Tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)

---

**Last Updated:** December 2025

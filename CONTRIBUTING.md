# Git workflow
git clone <repo-url>
git checkout member4-search        # your branch
# ...work, then:
git add <your files>
git commit -m "Add alpha-beta search"
git push origin member4-search     # then open a Pull Request on GitHub

# Get latest main into your branch (do this before opening a PR):
git fetch origin
git merge origin/main

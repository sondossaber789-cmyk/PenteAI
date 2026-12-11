#!/bin/bash
# Run ONCE by the team lead after cloning the (new) repo.
git checkout -b main 2>/dev/null || git checkout main
git add . && git commit -m "Initial project skeleton"
git push -u origin main
for b in member1-engine member2-moves member3-heuristics member4-search member5-gui member6-report; do
  git branch $b && git push -u origin $b
done

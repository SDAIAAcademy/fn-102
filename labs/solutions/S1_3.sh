#!/usr/bin/env bash
# Lab 1.3, five small commits.
source "$(dirname "$0")/common.sh"
lab start 1.3 --discard
cd "$WS/1.3/loans-report"
git init -q -b main
ident
git status --short | head -n 12
cp "$KIT/files/gitignore" .gitignore
key=$(sed -n 's/^api_key = //p' config/settings.ini)
printf 'CATALOGUE_API_KEY=%s\n' "$key" > .env
sed -i '/^api_key = /d' config/settings.ini
cp "$KIT/files/env.example" .env.example
git add loans scripts requirements.txt .gitattributes
git commit -q -m "Add the loans report code"
git add .gitignore
git commit -q -m "Ignore outputs, exports, caches and the .env file"
git add config .env.example
git commit -q -m "Keep the catalogue key in .env, not in settings.ini"
git add data
git commit -q -m "Add the synthetic loan logs and the branch list"
git add README.md
git commit -q -m "Say how to run the report"
git log --oneline
git status --short --ignored
lab check 1.3

#!/bin/sh
# Preview the site locally with the Jekyll and kramdown versions GitHub Pages uses.
#
#   tools/preview.sh          serve at http://localhost:4000 and rebuild on change
#   tools/preview.sh build    build once into docs/_site and exit
#
# Needs Ruby with Bundler, and a network connection (the first run downloads the gems
# into docs/vendor/, and every build fetches the remote theme). Nothing here is tracked by git.
set -e
cd "$(dirname "$0")/../docs"
bundle config set --local path vendor/bundle
bundle install --quiet
export PAGES_REPO_NWO="${PAGES_REPO_NWO:-local/site}"
if [ "$1" = "build" ]; then
  JEKYLL_ENV=production bundle exec jekyll build --config _config.yml,_config.local.yml
else
  bundle exec jekyll serve --config _config.yml,_config.local.yml
fi

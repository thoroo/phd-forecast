# Changelog

## Unreleased

Added:
- Publish Docker images and a GitHub Release when a new changelog version reaches main.
- Scan locked CRAN packages and the latest published Docker image weekly for known vulnerabilities.
- Check monthly for GitHub Actions updates with Dependabot.

Changed:
- Build and smoke-test Docker images only for changelog version bumps and on-demand workflow runs.

## 0.3.0

Fixed:
- Fix JSON serialization errors when rendering forecast plots.
- Calculate 50% and 80% semester milestone dates between checkpoints and show the same dates in both plots and the summary.
- Render the semester timeline when the simulation reaches no milestones.
- Preserve both calculators' inputs and the selected tab when switching languages.
- Prompt for remaining activity when the field is blank and restore the average forecast when a number is entered.
- Hide Scenario B in both average forecast views and the milestone summary when Advanced mode is off.

Added:
- Build and smoke-test the Docker image on pull requests and pushes to main.
- Publish smoke-tested Docker images to GitHub Container Registry with version and latest tags.

Changed:
- Build the Docker image on Rocker’s R runtime and install additional package build dependencies in a separate stage.
- Update the R package lockfile and drop unused recommended packages.

## 0.2.0
2026-10-03

Mainly updated translation keys, as well as R and renv.

Updated:
- R 4.5.2 to R 4.6.1
- renv 1.0.9 to 1.3.0
- Updated instructions with clearer meaning and formatting
- About tab uses markdown

Removed:
- renv env in .Rprofile as it is already defined in the Dockerfile

## 0.1.0
2026-09-26

Introduced initial app functionality.

Added:
- Calculating milestones based on previous fixed activity and an average prolongation moving forward.
    - Can show activity as either a timeline or when reaching percent of total activity
- Calculating milestones based on semester specific prolongation/activity values. Gives a slightly more accurate milestone estimate.
    - Can show activity as either a timeline or when reaching percent of total activity
- Added advanced mode
    - Able to change current date to a different one
    - Able to enable a comparison scenario, i.e., comparing a 10% to 20% prolongation.
- Instructions tab
- Changelog tab
- About tab
- Language selector
    - Added languages are English and Swedish.
# Profile setup

GitHub displays the root README of the public `YokaMakuto/YokaMakuto` repository on the profile. Publish the README and its referenced assets together to the default branch. [GitHub profile README requirements](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)

Edit the introduction and contact links in the root README. The theme-specific header SVGs visualize a six-step random walk with two equally likely actions per step. Each node marks a reachable state, with its area proportional to the chance of reaching that state on that step. The lime line traces one possible sequence. The contact buttons use a short animated underline. Visitors who prefer reduced motion see the complete lines immediately. Run `python scripts/generate_intro.py` to regenerate the headers and contact buttons. [Gmail artwork](https://github.com/simple-icons/simple-icons/blob/develop/icons/gmail.svg) · [LinkedIn artwork](https://github.com/devicons/devicon/blob/v2.18.0/icons/linkedin/linkedin-original.svg)

The stack logos are local SVGs and include alt text in the README. [Devicon v2.18.0](https://github.com/devicons/devicon/tree/v2.18.0) · [Icon license](../assets/stack/LICENSE)

The CUDA tile uses the NVIDIA mark from Simple Icons. [NVIDIA icon source](https://github.com/simple-icons/simple-icons/blob/develop/icons/nvidia.svg)

## Source count

The counter shows the combined CLOC result of **326,782** lines from December 6, 2026. It covers 23 repositories owned by `YokaMakuto`, including public and private repositories. CLOC counts code separately from blanks and comments. [Published scan result](https://github.com/YokaMakuto/YokaMakuto/blob/8421ca5fc68a4edbd59597e7c33cc97f9ddf13b2/README.md)

To refresh the counter, use authenticated GitHub access to list the account's owned repositories with all visibilities. Run this command in a clean checkout of each default branch and add the `SUM.code` values. These filters count application and test source and omit common documentation, configuration, and generated files. [GitHub repository API](https://docs.github.com/en/rest/repos/repos#list-repositories-for-the-authenticated-user)

```sh
cloc --quiet --json --vcs=git \
  --exclude-lang=JSON,YAML,XML,Markdown,reStructuredText,Text,TOML,INI \
  --exclude-ext=jsonl,csv,tsv,lock,map,svg \
  --exclude-dir=.git,node_modules,vendor,dist,build,.next,out,coverage,target,.venv,venv,generated,__pycache__ \
  --not-match-f='(\.min\.|\.generated\.)' \
  --skip-archive='(zip|tar|tar\.gz|gz|xz|7z|whl|jar|rpm|gem|egg)'
```

Update the combined total and repository count in [the counter SVG](../assets/code-count.svg), including its title, and in the README image’s alt text.

## Rendered previews

[Light desktop](previews/light.png) · [Dark desktop](previews/dark.png) · [Dark mobile](previews/mobile-dark.png)

## GitHub activity

The profile displays locally stored light and dark Pac-Man animations and a dated 31-day chart based on the contribution calendar GitHub shows to visitors. The activity workflow refreshes these SVGs daily after it is published to the default branch. It can also be run from **Actions → Refresh profile activity**. [Pac-Man contribution graph](https://github.com/abozanona/pacman-contribution-graph)

To refresh the daily chart locally, run `python scripts/generate_activity.py`.

## Research plate

To regenerate the earlier [research plate](PLATE.md), run the generator from the repository root with Python 3.10 or later.

```sh
python scripts/generate_plate.py
python scripts/generate_plate.py --check
```

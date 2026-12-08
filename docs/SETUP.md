# Profile setup

GitHub displays the root README of the public `YokaMakuto/YokaMakuto` repository on the profile. Publish the README and its referenced assets together to the default branch. [GitHub profile README requirements](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)

Edit the introduction in the root README. The stack logos are local SVGs and include alt text in the README. [Devicon v2.18.0](https://github.com/devicons/devicon/tree/v2.18.0) · [Icon license](../assets/stack/LICENSE)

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

## Research plate

To regenerate the earlier [research plate](PLATE.md), run the generator from the repository root with Python 3.10 or later.

```sh
python scripts/generate_plate.py
python scripts/generate_plate.py --check
```

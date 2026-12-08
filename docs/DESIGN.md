# Research plate design

## Five concepts

### 1. The Cost of a Shortcut

A research plate asks what happens to a route when an agent's actions become unreliable. Two computed policies share a single map, with the shortcut and detour giving the composition its asymmetry. A serif figure title, a survey grid, and restrained green and rust inks reference printed technical plates. The route that bends around the wall is the signature. It ties the profile to Assil's interest in agent behavior and exposes a real question a reader can check. One generated SVG per theme sits between a native introduction and the selected work.

### 2. Execution Trace

A narrow, continuous reading column follows a single C++ problem from input to invariant to result. A monospaced trace and strong sans-serif headings establish two registers. Black ink and one oxide-red mark isolate the operation that establishes the invariant. The profile reads like a worked solution and grounds the computer science identity in reasoning readers can inspect. A static trace SVG and Markdown project entries would fit in GitHub's single column. The concept depends on selecting a representative, well-documented solution.

### 3. A Surface for Light

Three panoramic strips show the same scene as a wave surface, refracted rays, and the resulting caustic pattern. An indigo-and-chalk palette and small roman captions give each stage the character of an optical print. The signature is the focusing of individual rays into a bright band. It brings Assil's physics simulation to the foreground and shows the connection between equations and observable outputs. The strips would come from a reproducible optics model and stack vertically as repository images. They need enough width to preserve fine structures on phones.

### 4. Counterexamples

An annotated specimen sheet begins with one small case where a machine learning implementation can give a misleading answer. Inputs and outputs sit in a tight block, with a graphite note in the margin explaining the mechanism. Grotesk headings and amber brackets make the decisive pair of values the motif. The concept presents debugging and experimental skepticism as skills that can be demonstrated directly. Native Markdown and an SVG for the annotated case would let this work without interactive elements. Additional cases would need individually verified examples to keep the theme credible.

### 5. Exploded Assembly

A vertical cutaway lifts parts of a real program out of the order in which a reader normally encounters them. A narrow central axis passes through input, model, and output layers, with labels set in a condensed sans-serif and a single cobalt line marking the data flow. The signature is the space between the layers, where an engineering decision becomes visible. It would frame Assil's interest in how systems fit together, with the caustics simulator supplying a verified architecture. GitHub could stack a single figure and plain Markdown links. Fine labels would compete with the profile copy for mobile space.

| Concept | Originality | Sophistication | Memorability | Feasibility | Authenticity | Longevity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| The Cost of a Shortcut | 5 | 5 | 5 | 5 | 5 | 5 |
| Execution Trace | 4 | 4 | 4 | 5 | 4 | 5 |
| A Surface for Light | 5 | 5 | 5 | 3 | 5 | 4 |
| Counterexamples | 4 | 4 | 4 | 5 | 4 | 5 |
| Exploded Assembly | 4 | 5 | 4 | 4 | 4 | 4 |

Scores use a five-point design scale. The research plate wins because the question, the image, and the computation all point to Assil's stated reinforcement-learning focus. It makes sense on first sight and rewards a second look at the model. The other concepts would foreground a single programming exercise, a single project, or a series of cases that would need more evidence. Badge dashboards, terminal imitations, and refinished contribution graphs were ruled out during concept development.

## Design system

- **Composition.** A native profile heading and opening paragraph establish authorship. The figure occupies the full readable column. Caption, selected work, and research interests follow as single-column text. Plot paths are offset within a common frame, leaving enough negative space to see where their behavior diverges.
- **Typography.** GitHub's native Markdown lettering carries the name, body, and links. Georgia with a system serif fallback carries the plate title. A system monospaced face identifies the method, map features, and legend. The figure's main claim also appears in selectable text under it.
- **Color and form.** Warm paper and deep green-black are the grounds. Teal marks the solid detour and rust marks the dashed shortcut. Hatching identifies failure cells and filled cells identify the wall. Endpoints are distinguished by a circle and a diamond. Shape and line style carry the map alongside color.
- **Rhythm.** An asymmetric map gives way to a compact caption, three project entries, and a short research paragraph. Spacing around copy follows GitHub's default Markdown rhythm. There are no decorative icons.
- **Rendering.** The frame contains its own background in each theme. GitHub serves the appropriate asset via `picture`, with the light figure as the fallback. The profile remains legible in a narrow column because all essential copy is Markdown, and the alt and caption carry the visual result.

| Figure role | Light | Dark |
| --- | --- | --- |
| Paper | `#F7F4EA` | `#172522` |
| Main text | `#192B28` | `#EFF2E8` |
| Labels | `#485E56` | `#B2C5B9` |
| Dashed shortcut | `#A43B21` | `#FF9B76` |
| Solid detour | `#205F52` | `#A5DCC1` |

## Design review

The first render packed the caption against the figure and reduced the legend and map labels to a few pixels on phones. The final version gives the image its own paragraph, enlarges the legend and labels, and removes the grid dimensions from the plate header. The count stays in the model notes, where it helps reproduce the experiment. Shortening the caption and project entries also made the mobile reading order faster.

The stair-step detour and hatched strip give the plate a recognizable shape, and the route geometry comes from the actual policies. The three project entries point to code for each technical claim. The caption and alt text carry the finding at sizes where labels may still be small.

Chromium rendered both theme assets at desktop and phone widths, with an additional overflow check at 320 pixels. GitHub's Markdown API preserved the supported `picture` structure and alt text in a sample.

## References

The supplied gallery's editorial layouts and theme-switcher demonstrate how much a single local image and native Markdown can carry. [Awesome GitHub Profile](https://github.com/beydemirfurkan/awesome-github-profile#readme)

Simon Willison's profile puts named work and links with clear destinations up front. Nate Moore's profile repository makes the implementation of its generated image inspectable. Those were the references for the project entries and the visible source link. [Simon Willison](https://github.com/simonw/simonw) · [Nate Moore](https://github.com/natemoo-re/natemoo-re)

GitHub documents relative paths and theme-specific figures. [GitHub Markdown syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) · [GitHub's theme-aware image guide](https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/)

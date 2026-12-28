# dylanbaumgartner.ch

Source of [dylanbaumgartner.ch](https://dylanbaumgartner.ch): projects, writing, the Claude skills I use, and my CV. Plain HTML and CSS served by GitHub Pages, with no build step.

## Layout

```
index.html               the whole site
assets/site.css          four greys, Literata, layout
assets/site.js           fills the skills list from mrspacerobot/skills/skills.json
assets/fonts/            Literata (SIL Open Font License, see OFL.txt)
assets/img/              pictures, dithered to the page's four greys
files/                   CV and the AI Agent Architecture book
tools/                   scripts that make the pictures
CNAME                    the custom domain for GitHub Pages
```

## Pictures

Every picture is dithered to the same four greys as the page, one dot per CSS pixel. To add one:

```bash
gcc -O3 -o /tmp/dither tools/dither.c
python3 tools/eink.py screenshot.png assets/img/name.png --width 400
```

Use `--gamma` above 1 to darken thin lines and `--contrast` to lift a flat photo. Then add the `<img>` with its real width and height.

The opening map is drawn from Swiss Freeride 3D's line data:

```bash
pip install cairocffi numpy pillow
python3 tools/render_map.py ../swiss-freeride-3d/public/data/lines.json assets/img/freeride-lines.png
```

The line data comes from camptocamp.org (CC BY-SA), so the map is shared under CC BY-SA too.

## Skills

The skills list is written into `index.html` and refreshed in the browser from [`skills.json`](https://github.com/mrspacerobot/skills/blob/main/skills.json) in the skills repository. A new skill shows up here once it is pushed there. The HTML copy is the fallback, so update it now and then.

## Publishing

GitHub Pages serves the `main` branch from the root. Settings → Pages → Build and deployment: "Deploy from a branch", `main`, `/ (root)`, custom domain `dylanbaumgartner.ch`, "Enforce HTTPS".

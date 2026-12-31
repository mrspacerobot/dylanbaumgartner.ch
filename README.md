# dylanbaumgartner.ch

Source of [dylanbaumgartner.ch](https://dylanbaumgartner.ch): projects, writing, the Claude skills I use, and my CV. Plain HTML and CSS served by GitHub Pages, with no build step.

## Layout

```
index.html               the whole site, with the mountain drawing as inline SVG
assets/site.css          poster colours, Sofia Sans, layout
assets/site.js           fills the skills list from mrspacerobot/skills/skills.json
assets/fonts/            Sofia Sans (SIL Open Font License, see OFL-SofiaSans.txt)
assets/img/              Swiss Freeride 3D screenshot and the link preview image
files/                   CV and the AI Agent Architecture book
tools/                   dithering and map scripts from the first, greyscale design
CNAME                    the custom domain for GitHub Pages
```

## Pictures

`assets/img/swiss-freeride-3d.jpg` is a 1200 x 900 screenshot of [Swiss Freeride 3D](https://swiss-freeride-3d.vercel.app). `assets/img/poster.jpg` is the top of this page at 1200 x 630, used as the preview when the link is shared; retake it if the header changes.

## Skills

The skills list is written into `index.html` and refreshed in the browser from [`skills.json`](https://github.com/mrspacerobot/skills/blob/main/skills.json) in the skills repository. A new skill shows up here once it is pushed there. The HTML copy is the fallback, so update it now and then.

## Publishing

GitHub Pages serves the `main` branch from the root. Settings → Pages → Build and deployment: "Deploy from a branch", `main`, `/ (root)`, custom domain `dylanbaumgartner.ch`, "Enforce HTTPS".

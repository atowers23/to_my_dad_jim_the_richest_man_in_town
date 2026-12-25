# Dad's Show Finder

A Christmas 2026 gift: the best-rated TV shows and movies on Dad's streaming services, sorted by IMDb rating.

Live at https://atowers23.github.io/to_my_dad_jim_the_richest_man_in_town/

The app is `index.html`; all titles live in `data.json`, which is refreshed monthly.

## Changing the photo, cover or icon

The opening screen is `cover.jpg` (1080×1440). The home screen icons are `photo-icon-192.png`, `photo-icon-512.png` and `photo-icon-maskable-512.png` (same picture with extra margin).

- **Easiest:** start a chat with Claude, attach the new photo, and ask it to update the cover and icon in the GitHub repo `atowers23/to_my_dad_jim_the_richest_man_in_town`. The `design/` folder holds the cover and icon layouts it can re-use: `cover-fireplace.html` (cover layout; expects a background-free photo named `cutout.png` beside it), `scenes.py` (the Christmas backgrounds) and `icon-source.html`.
- **By hand:** on GitHub, open the repo, choose **Add file → Upload files**, and upload new images with exactly the same file names. The site updates within a couple of minutes.

The opening cover updates on the phone by itself the next time the app is opened. The home screen icon does not: remove the app from the home screen, clear the site's data in Chrome, and add it again.

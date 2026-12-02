# Hosts365 theme

Custom WordPress block theme for [hosts365.co.uk](https://hosts365.co.uk). It doesn't use a page builder, and its fonts are self-hosted.

## Brand

| Token | Hex | Use |
|---|---|---|
| Midnight | `#0B1424` | Text, dark sections |
| Cobalt | `#2347E0` | Accent, buttons, links, logo tile |
| Sky | `#7D97FF` | Accent on dark backgrounds |
| Slate | `#475569` | Body copy |
| Mist | `#F8FAFC` | Panels and backgrounds |

Fonts: **Space Grotesk** for headings and the wordmark, **Inter** for body text. Both are self-hosted in `assets/fonts` and released under the SIL Open Font License.

Logo: a lowercase "hosts" followed by "365" in a cobalt tile (`.h365-logo` in `assets/css/hosts365.css`).

## Structure

- `theme.json`: colours, type scale, spacing and element styles
- `parts/`: header and footer
- `templates/`: page, single, index and 404
- `patterns/`: homepage sections
- `assets/css/hosts365.css`: the few brand extras that `theme.json` can't express

## Deploying

The theme is deployed with cPanel's **Git™ Version Control**: clone this repo into `wp-content/themes/hosts365` on the staging site, then use **Pull** to update it. Always test on staging.hosts365.co.uk before going live.

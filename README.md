# leonwerd.com

The website for Leon Werd and Leon Werd Press.

## How it's organized

- `site/` holds every file that goes live in SiteGround's `public_html`.
- `.github/workflows/deploy.yml` copies `site/` to SiteGround.
- `draft` is where changes are prepared. `main` is what's live.

## How an update goes live

1. Changes are made on the `draft` branch. Nothing deploys from `draft`.
2. Leon reviews a summary and screenshots in chat.
3. Leon approves in chat with the exact phrase **Publish Leon Werd Now**.
4. `draft` is merged into `main`, and GitHub copies `site/` to
   `www/leonwerd.com/public_html` within a minute or two. Files removed from
   `site/` are removed from the server, except the `.well-known` folder,
   which is never touched.

SiteGround's Dynamic Cache is turned off by `site/.htaccess`
(`Cache-Control: private`), so updates show immediately.

## Safeguards

- The SiteGround key is stored only as a secret of the `production`
  environment, which accepts deploys from `main` only.
- Every change is recorded in the history, so any update can be rolled back.

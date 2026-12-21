# leonwerd.com

The website for Leon Werd and Leon Werd Press.

## How it's organized

- `site/` holds every file that goes live in SiteGround's `public_html`.
- `.github/workflows/deploy.yml` copies `site/` to SiteGround.

## How an update goes live

1. A change to `site/` is saved to the `main` branch.
2. GitHub starts the deploy and **waits for Leon's approval**.
3. Leon opens the waiting deploy (Actions tab, or the email from GitHub),
   clicks **Review deployments**, ticks **production** and clicks
   **Approve and deploy**.
4. The files are copied to `www/leonwerd.com/public_html`. Files that were
   removed from `site/` are removed from the server, except `.well-known`
   and `.htaccess`, which are never touched.
5. Flush SiteGround's cache if the old page still shows
   (Site Tools > Speed > Caching).

## Why the gate is safe

The SiteGround key is stored only as a secret of the `production`
environment, and that environment requires Leon's approval. Anything that
tries to use the key has to wait for that approval.

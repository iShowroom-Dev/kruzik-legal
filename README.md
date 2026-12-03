# Kruzik privacy and account deletion

Public site: https://ishowroom-dev.github.io/kruzik-legal/

- Privacy URL for the stores: https://ishowroom-dev.github.io/kruzik-legal/privacy/
- Account deletion URL for Google Play: https://ishowroom-dev.github.io/kruzik-legal/delete-account/
- Each page has Czech (`cs/`), English (`en/`) and German (`de/`) versions. The app opens its selected language directly.

This repository contains **only public website source**. It contains no Unity project, private server credentials or customer data. Firebase's web API key is public app configuration; the server verifies the signed-in identity and fresh authentication before accepting deletion. The website has no analytics scripts, external fonts or persistent auth session.

## Edit and publish

Edit `en.json`, `cs.json`, `de.json`, `assets/site.css` and/or `assets/account.js`. Run `python generate.py` and commit the regenerated HTML. GitHub Pages serves the root of `main`; `.nojekyll` disables Jekyll processing. The private Kruzik mobile repository keeps the matching source under `Web/AccountPrivacy/` and an explicit publish script under `Web/PublishAccountPrivacy.ps1`.

## Backend

The existing Kruzik Firebase project owns `requestAccountDeletion`, `getAccountDeletionStatus` and `sweepAccountDeletions` in `europe-west1`. Backend source, emulator tests and operations instructions are in `Backend/Firebase/` of the private mobile repository. Passwords go directly to Google Firebase, not to the deletion backend. A random receipt permits progress checks after credentials are blocked. No tokens or account identifiers are placed in page URLs.

## Known legacy exception

Three existing shared snapshots predate owner tracking. The owner explicitly requested preserving their links. They cannot be automatically assigned to a deleting user and remain an unresolved release-review item. New links store a private owner identifier and are removed by account cleanup. The pages disclose this limitation.

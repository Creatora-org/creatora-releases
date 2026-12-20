# Publishing Creatora releases

The distribution repository holds versioned release assets for the three projects. Its catalog workflow generates the README from stable releases and links directly to the uploaded binaries.

## Required credentials

Create a fine-grained GitHub token with **Contents: read and write** permission for only `Creatora-org/creatora-releases`. Store it in the source workflows as the Actions secret `CREATORA_RELEASES_TOKEN`. Use the same secret name in the Creatora OBS Companion and CreatoraWave GitHub repositories and in the CreatoraWave and PokeOverlay Forgejo repositories. The Forgejo Windows runner for CreatoraWave also requires the GitHub CLI (`gh`) on its PATH.

- Companion: publishes `companion-vX.Y.Z` stable releases and `companion-tX.Y.Z` prereleases.
- CreatoraWave: publishes `wave-vX.Y.Z` containing the installer and standalone executable. Its updater filters on this tag prefix and verifies the GitHub SHA-256 digest.
- PokeOverlay: publishes `pokeoverlay-<commit SHA>` on each update to main and on manual workflow runs.

The catalog updates upon publication and also on a schedule. It can be refreshed manually under Actions → Update download catalog.

# Publishing Creatora releases

Each project publishes releases to its own repository and mirrors the same binaries to this distribution repository. Its catalog workflow generates the README from stable releases and links directly to the uploaded binaries.

## Required credentials

Create a fine-grained GitHub token with **Contents: read and write** permission for only `Creatora-org/creatora-releases`. Store it in the source workflows as the Actions secret `CREATORA_RELEASES_TOKEN`. Use the same secret name in the Creatora OBS Companion, CreatoraWave, and CreatoraPokeOverlay GitHub repositories and in the CreatoraWave Forgejo repository. For the CreatoraWave Forgejo workflow, the token must also have **Contents: read and write** permission for `Creatora-org/CreatoraWave`. This lets Forgejo publish the same version to the private GitHub source repository even if the GitHub workflow has not yet run. The matching version tag must exist in the GitHub source repository. The Forgejo Windows runner also requires the GitHub CLI (`gh`) on its PATH.

- Companion: publishes the original version tag in its source repository, then mirrors it as `companion-vX.Y.Z` (stable) or `companion-tX.Y.Z` (prerelease). The central release contains the ZIP packages; SHA-256 sidecars remain in the Companion source repository.
- CreatoraWave: publishes `vX.Y.Z` to its own GitHub repository and Forgejo, and mirrors the installer and standalone executable as `wave-vX.Y.Z` here. Its updater filters on this tag prefix and verifies the GitHub SHA-256 digest.
- CreatoraPokeOverlay: publishes a four-part version tag `vX.Y.Z.W` to its [own GitHub repository](https://github.com/Creatora-org/CreatoraPokeOverlay) and mirrors it here as `pokeoverlay-vX.Y.Z.W`. Explicit version tags are supported; untagged updates to main derive the next revision from the most recent reachable version tag.

The catalog updates upon publication and also on a schedule. It can be refreshed manually under Actions → Update download catalog.

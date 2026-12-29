# Publishing Creatora releases

Each project publishes releases to its own repository and mirrors the same binaries to this distribution repository. Its catalog workflow generates the README from stable releases and links directly to the uploaded binaries.

New releases use CalVer `YY.MM.V`. The two-digit year and month are UTC, and the release counter starts at 1 each month.

## Required credentials

Create a fine-grained GitHub token with **Contents: read and write** permission for only `Creatora-org/creatora-releases`. Store it in the source workflows as the Actions secret `CREATORA_RELEASES_TOKEN`. Use the same secret name in the Creatora OBS Companion, CreatoraWave, CreatoraPokeOverlay, and NeonPath GitHub repositories and in the CreatoraWave Forgejo repository. For the CreatoraWave Forgejo workflow, the token must also have **Contents: read and write** permission for `Creatora-org/CreatoraWave`. This lets Forgejo publish the same version to the private GitHub source repository even if the GitHub workflow has not yet run. The matching version tag must exist in the GitHub source repository. The Forgejo Windows runner also requires the GitHub CLI (`gh`) on its PATH.

- Companion: publishes the original version tag in its source repository, then mirrors it as `companion-vYY.MM.V` (stable) or `companion-tYY.MM.V` (prerelease). The central release contains the ZIP packages; SHA-256 sidecars remain in the Companion source repository.
- CreatoraWave: publishes `vYY.MM.V` to its own GitHub repository and Forgejo, and mirrors the installer and standalone executable as `wave-vYY.MM.V` here. Its updater filters on this tag prefix and verifies the GitHub SHA-256 digest.
- CreatoraPokeOverlay: publishes `vYY.MM.V` to its [own GitHub repository](https://github.com/Creatora-org/CreatoraPokeOverlay) and mirrors it here as `pokeoverlay-vYY.MM.V`.
- NeonPath publishes a new `vYY.MM.V` tag to its source repository and mirrors the Windows x64 setup and portable executables and macOS Apple Silicon installer and app archive here as `neonpath-vYY.MM.V`.

The catalog updates upon publication and also on a schedule. It can be refreshed manually under Actions → Update download catalog.

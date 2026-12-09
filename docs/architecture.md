# Architecture

`printers/<id>/` contains machine-specific evidence, references, working configs, hardware and calibration records. `procedures/`, `tools/`, `schemas/` and `templates/` are reusable. Git tracks reviewed text; local storage retains raw captures and large artifacts. A manifest relates each reviewed artifact to its local original via SHA-256, capture time and version.

## Configuration states

- Factory: original hardware and firmware for the exact printer revision.
- Upstream: unmodified, version-pinned example or system profile; not necessarily factory.
- As-found: captured before any intentional tuning, including unknowns and existing mistakes.
- Working: accepted intended deployment, separate from observations.
- Planned: proposed changes, never presented as installed.

A print record ties the machine hardware revision, loaded config, Orca resolved profiles, generated G-code and available runtime observations to one job. Unknown or unobservable settings remain explicit. A runtime snapshot is not proof of all intermediate states. Use Git tags for accepted baselines; no automated deployment in the initial scope.

# Changelog

All notable changes to `simaptic-pack-powershell-lateral-movement` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.0.2]

### Fixed

- `invoke_psexec` error message still referenced "Empire Agent"; renamed to "Simaptic beacon".

## [1.0.1]

### Fixed

- `invoke_smbexec` is now marked `opsec_safe: false`, since it creates a service on the target, as its psexec sibling is marked.

## [1.0.0]

### Added

- Initial release: the `powershell-lateral-movement` modules, split from Empire core.

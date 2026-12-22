# [0.26.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.25.0...v0.26.0) (2026-12-22)


### Bug Fixes

* **deps:** resolve open Dependabot advisories ([e44c8e0](https://github.com/easytocloud/Mac-letterhead/commit/e44c8e02e70692cd9e6a66f5b811a2c6a51f10aa))
* render documents with in-page links in the ReportLab backend ([93ce7d5](https://github.com/easytocloud/Mac-letterhead/commit/93ce7d509ee0a3a8b0b1335f36fb7890348c14fe)), closes [#heading](https://github.com/easytocloud/Mac-letterhead/issues/heading)
* stop the ReportLab backend losing headings and table content ([0c628f4](https://github.com/easytocloud/Mac-letterhead/commit/0c628f41e70c8d64d3d75f438117ead16caea51d))
* stop the ReportLab backend losing list, quote and code text ([e3fe680](https://github.com/easytocloud/Mac-letterhead/commit/e3fe680518e0ec284bcab9ccfa2a801adaeb309d))


### Features

* support Python 3.13 and 3.14 ([e7fcf00](https://github.com/easytocloud/Mac-letterhead/commit/e7fcf000a46faf21805aabc9398faac7f71b2918))

# [0.25.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.24.4...v0.25.0) (2026-10-28)


### Features

* require Python 3.11+ and resolve Dependabot advisories (Pillow 13, Brotli, MCP, OTel, npm) ([#44](https://github.com/easytocloud/Mac-letterhead/issues/44)) ([31ff316](https://github.com/easytocloud/Mac-letterhead/commit/31ff316651c170b7d57629c4bef83054312e8826))

## [0.24.4](https://github.com/easytocloud/Mac-letterhead/compare/v0.24.3...v0.24.4) (2026-10-05)


### Bug Fixes

* **deps:** resolve Dependabot advisories for PyJWT, httpx2, WeasyPrint and npm tooling ([#39](https://github.com/easytocloud/Mac-letterhead/issues/39)) ([908c50e](https://github.com/easytocloud/Mac-letterhead/commit/908c50e34e0308c5a6ca390f8dde78da9bbda60e))

## [0.24.3](https://github.com/easytocloud/Mac-letterhead/compare/v0.24.2...v0.24.3) (2026-09-02)


### Bug Fixes

* correct MCP install docs and tighten core-dependency error messages ([45f7138](https://github.com/easytocloud/Mac-letterhead/commit/45f7138e00928c0671db71a6383f2aaaaec79c98))

## [0.24.2](https://github.com/easytocloud/Mac-letterhead/compare/v0.24.1...v0.24.2) (2026-08-05)


### Bug Fixes

* honour each page's safe area on multi-page letterheads (1/2/3-page templates) ([4a71b36](https://github.com/easytocloud/Mac-letterhead/commit/4a71b366ee1e79f0d4962a3326fda251e9abef00))

## [0.24.1](https://github.com/easytocloud/Mac-letterhead/compare/v0.24.0...v0.24.1) (2026-08-05)


### Bug Fixes

* **mcp,dxt:** handle unresolved ${user_config.*} placeholders and generic-server style routing ([9f0a805](https://github.com/easytocloud/Mac-letterhead/commit/9f0a805559aeaf70de867e0d1b53e3f498c63511))

# [0.24.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.23.0...v0.24.0) (2026-08-05)


### Features

* Preview.app safe-area path, PDF metadata injection, MCP output-dir, kill default page numbers ([d1a6442](https://github.com/easytocloud/Mac-letterhead/commit/d1a6442ec7ae29d7ccf704f2172a156bd353f2d7))

# [0.23.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.22.0...v0.23.0) (2026-08-05)


### Features

* **front-matter:** per-document overrides via YAML front matter ([364a8a5](https://github.com/easytocloud/Mac-letterhead/commit/364a8a58b3e4a4d1dc689ff5440802288af3abf7))

# [0.22.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.21.0...v0.22.0) (2026-08-05)


### Features

* **droplet:** preview safe area on double-click ([7902821](https://github.com/easytocloud/Mac-letterhead/commit/790282113e24fb786512654cfc3ae5057d12171a))

# [0.21.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.20.1...v0.21.0) (2026-08-05)


### Features

* **safe-area:** three-tier safe-area detection + preview visualization ([5dcc683](https://github.com/easytocloud/Mac-letterhead/commit/5dcc6834afecaefdac96a5a158179cb7f3d71863))

## [0.20.1](https://github.com/easytocloud/Mac-letterhead/compare/v0.20.0...v0.20.1) (2026-08-05)


### Bug Fixes

* **packaging:** add missing PyPI classifiers so the Python-versions badge renders ([958df05](https://github.com/easytocloud/Mac-letterhead/commit/958df056e2c8c74cff86495c954075dc179bbfc4))

# [0.20.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.19.0...v0.20.0) (2026-08-05)


### Features

* **brew:** add Homebrew formula publication via easytocloud/tap ([56749e8](https://github.com/easytocloud/Mac-letterhead/commit/56749e8a87fa7527b76e27188574b810cbb3329e))

# [0.19.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.9...v0.19.0) (2026-08-05)


### Features

* **mcp:** add ToolAnnotations to every MCP tool ([fec0036](https://github.com/easytocloud/Mac-letterhead/commit/fec0036da7719eff6c7df2507c423fe534bf3c75))

## [0.18.9](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.8...v0.18.9) (2026-08-05)


### Bug Fixes

* **brand:** shorten server.json description to fit the 100-char registry limit ([22d41a9](https://github.com/easytocloud/Mac-letterhead/commit/22d41a988585a828f6d499326d7979106fae30fd))

## [0.18.8](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.7...v0.18.8) (2026-08-05)


### Bug Fixes

* **ci:** retry PyPI publish on transient Sigstore/TUF errors ([3bf9493](https://github.com/easytocloud/Mac-letterhead/commit/3bf94939a816fb513f1a5a6eeb80cacbf9aed971)), closes [#1](https://github.com/easytocloud/Mac-letterhead/issues/1)

## [0.18.7](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.6...v0.18.7) (2026-08-05)


### Bug Fixes

* **ci:** use github-oidc for mcp-publisher login instead of PAT ([1bf16fe](https://github.com/easytocloud/Mac-letterhead/commit/1bf16feab89cc12cb5ac0edbd2ed1fe7a4156717))

## [0.18.6](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.5...v0.18.6) (2026-08-05)


### Bug Fixes

* **ci:** give gh release list a repo context in publish-mcp-registry ([0751a05](https://github.com/easytocloud/Mac-letterhead/commit/0751a056a076baf3d9fa7b4df790fd9e58a1836e))

## [0.18.5](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.4...v0.18.5) (2026-08-05)


### Bug Fixes

* **mcp-registry:** restore workflow_run trigger and align server.json with 2025-12-11 schema ([8120aa0](https://github.com/easytocloud/Mac-letterhead/commit/8120aa04878626c4066a95375ac59a0800dfad42))

## [0.18.4](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.3...v0.18.4) (2026-08-04)


### Bug Fixes

* **mcp:** migrate to MCP SDK 2.0 constructor-based handler API ([#24](https://github.com/easytocloud/Mac-letterhead/issues/24)) ([da07fdb](https://github.com/easytocloud/Mac-letterhead/commit/da07fdb9d2dc1488722c53ceab2f9a6c3b592881))

## [0.18.3](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.2...v0.18.3) (2026-06-19)


### Bug Fixes

* **ci:** build .mcpb inline in release job to avoid dash incompatibility ([6d1135a](https://github.com/easytocloud/Mac-letterhead/commit/6d1135a9bbb1bd2ae6d3881b706528588667669c))

## [0.18.2](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.1...v0.18.2) (2026-06-19)


### Bug Fixes

* **install:** clearer error when letterhead PDF or directory is missing ([5ada677](https://github.com/easytocloud/Mac-letterhead/commit/5ada677d10b2b1eaf07f436073788a45d8be9057))

## [0.18.1](https://github.com/easytocloud/Mac-letterhead/compare/v0.18.0...v0.18.1) (2026-06-19)


### Bug Fixes

* **droplet:** keep --version clean when WeasyPrint can't initialize ([6b7f2a4](https://github.com/easytocloud/Mac-letterhead/commit/6b7f2a4e478306b3d191fa19ca6f4516658acb99))

# [0.18.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.17.0...v0.18.0) (2026-06-19)


### Features

* **droplet:** remove in-app self-update; document reinstall and --unpinned ([4c11f6b](https://github.com/easytocloud/Mac-letterhead/commit/4c11f6b60960ba1c136343bf6cc8711e66b84a4d))

# [0.17.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.16.5...v0.17.0) (2026-06-19)


### Features

* **install:** add --unpinned flag for auto-updating droplets ([3980a33](https://github.com/easytocloud/Mac-letterhead/commit/3980a33de79b4b4e50cfabf46b0813cb9ca586b5))

## [0.16.5](https://github.com/easytocloud/Mac-letterhead/compare/v0.16.4...v0.16.5) (2026-06-19)


### Bug Fixes

* **security:** allow CSS from system temp dir, not just $HOME ([52be998](https://github.com/easytocloud/Mac-letterhead/commit/52be998cb213216e283251267403a4c0c440217b))

## [0.16.4](https://github.com/easytocloud/Mac-letterhead/compare/v0.16.3...v0.16.4) (2026-06-19)


### Bug Fixes

* keep destructive Desktop ops inside droplet's TCC scope ([8ead77a](https://github.com/easytocloud/Mac-letterhead/commit/8ead77af5d7c54f67c7ddfa2dcc51c6f78fe351d))

## [0.16.3](https://github.com/easytocloud/Mac-letterhead/compare/v0.16.2...v0.16.3) (2026-06-19)


### Bug Fixes

* use semver comparison in droplet self-update version check ([0b5f2db](https://github.com/easytocloud/Mac-letterhead/commit/0b5f2db10867bf027649b01f693118e0ccc99710))

## [0.16.2](https://github.com/easytocloud/Mac-letterhead/compare/v0.16.1...v0.16.2) (2026-06-19)


### Bug Fixes

* detach droplet self-updater from parent process group ([ccddf62](https://github.com/easytocloud/Mac-letterhead/commit/ccddf62806a70164d1517cd3e18470192da88035))

## [0.16.1](https://github.com/easytocloud/Mac-letterhead/compare/v0.16.0...v0.16.1) (2026-06-19)


### Bug Fixes

* resolve uvx dynamically and harden droplet runtime for macOS 27 ([b561033](https://github.com/easytocloud/Mac-letterhead/commit/b561033cd4b0c84005fee36be08396b68f5346f2))

# [0.16.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.10...v0.16.0) (2026-04-24)


### Features

* **security:** fix temp file leaks, CSS path traversal, and markdown size limit ([0289401](https://github.com/easytocloud/Mac-letterhead/commit/02894017460df2cd231b1930423994f51b2fdc4b))

## [0.15.10](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.9...v0.15.10) (2026-04-03)


### Bug Fixes

* **mcp:** suppress logging and defer AppKit imports for MCP server ([470a0f8](https://github.com/easytocloud/Mac-letterhead/commit/470a0f81d4d2ed4741ba59177081c292007459a6))

## [0.15.9](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.8...v0.15.9) (2026-04-03)


### Bug Fixes

* **mcp:** defer server initialization until run_mcp_server is called ([87b138f](https://github.com/easytocloud/Mac-letterhead/commit/87b138fd76f11eb4017cd906914095ea0a2412da))

## [0.15.8](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.7...v0.15.8) (2026-03-24)


### Bug Fixes

* **deps:** pin pyjwt>=2.12.0 to address CVE-2026-32597 ([a7ca2f8](https://github.com/easytocloud/Mac-letterhead/commit/a7ca2f834d34a4b93594100425e6eef368f69d2c))

## [0.15.7](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.6...v0.15.7) (2026-03-02)


### Bug Fixes

* use MCP_PUBLISHER_TOKEN PAT for mcp-publisher login ([e4eeae7](https://github.com/easytocloud/Mac-letterhead/commit/e4eeae74c95a42e5909aebeeae742526452df67d))

## [0.15.6](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.5...v0.15.6) (2026-03-02)


### Bug Fixes

* add mcp-publisher login step before publish ([6031ca7](https://github.com/easytocloud/Mac-letterhead/commit/6031ca78873aced90b966f3fe316098103766608))

## [0.15.5](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.4...v0.15.5) (2026-03-02)


### Bug Fixes

* target arm64 mcp-publisher binary for macos-latest runners ([3dd1a3f](https://github.com/easytocloud/Mac-letterhead/commit/3dd1a3f875319d2afaa813cb7686dcede71815ce))

## [0.15.4](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.3...v0.15.4) (2026-03-02)


### Bug Fixes

* use gh release list instead of unsupported --latest flag ([a7ad14a](https://github.com/easytocloud/Mac-letterhead/commit/a7ad14a2e39b3e08b84d03a2b5ee07b01ba0795e))

## [0.15.3](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.2...v0.15.3) (2026-03-02)


### Bug Fixes

* trigger publish-mcp-registry via workflow_run instead of tag push ([2810472](https://github.com/easytocloud/Mac-letterhead/commit/281047284cd84ed94dc206fd82881cd9f2c580cb))

## [0.15.2](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.1...v0.15.2) (2026-03-02)


### Bug Fixes

* convert mcp-name to hidden HTML comment for registry verification ([51373c3](https://github.com/easytocloud/Mac-letterhead/commit/51373c32aa79fd2f6ac787e1932e86aaed014a55))

## [0.15.1](https://github.com/easytocloud/Mac-letterhead/compare/v0.15.0...v0.15.1) (2026-03-02)


### Bug Fixes

* keep DXT manifest version in lockstep with package version ([3cbd301](https://github.com/easytocloud/Mac-letterhead/commit/3cbd3019efce1377990d19bb9f1fc52d42763024))

# [0.15.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.14.3...v0.15.0) (2026-03-01)


### Bug Fixes

* correct DXT manifest and build toolchain for mcpb packer ([2159ad7](https://github.com/easytocloud/Mac-letterhead/commit/2159ad756ee138acf41d752c3b03e368ac4b6fd8))


### Features

* add Desktop Extension (DXT) for one-click Claude installation ([d42104b](https://github.com/easytocloud/Mac-letterhead/commit/d42104b5928e53592cd18795afa7778edd9ba203))

## [0.14.3](https://github.com/easytocloud/Mac-letterhead/compare/v0.14.2...v0.14.3) (2026-03-01)


### Bug Fixes

* pin cryptography>=46.0.5 to address subgroup attack vulnerability ([a6d26e3](https://github.com/easytocloud/Mac-letterhead/commit/a6d26e3c59c5cf8c309ecb75d489785196fdd981))

## [0.14.2](https://github.com/easytocloud/Mac-letterhead/compare/v0.14.1...v0.14.2) (2026-03-01)


### Bug Fixes

* resolve remaining security vulnerabilities in transitive dependencies ([7348802](https://github.com/easytocloud/Mac-letterhead/commit/7348802a61886cb2cc220383e7e1296f7aa27fad))

## [0.14.1](https://github.com/easytocloud/Mac-letterhead/compare/v0.14.0...v0.14.1) (2026-03-01)


### Bug Fixes

* upgrade dependencies to address security vulnerabilities ([ee95775](https://github.com/easytocloud/Mac-letterhead/commit/ee95775289f5a57f433d8a893eef6838a1d1cdb7))

# [0.14.0](https://github.com/easytocloud/Mac-letterhead/compare/v0.13.9...v0.14.0) (2025-10-12)


### Features

* publish Mac-letterhead to MCP Registry ([35325c5](https://github.com/easytocloud/Mac-letterhead/commit/35325c5a1feda4a39af62ae248defc941585c571))

# Changelog

All notable changes to this project will be managed automatically by semantic-release.

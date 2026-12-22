// semantic-release hard-depends on @semantic-release/npm, which bundles the
// whole npm CLI. .releaserc.json does not use that plugin, so package.json
// "overrides" points it here. Fail loudly if anyone ever enables it.
throw new Error(
  "@semantic-release/npm is stubbed out in this repo; remove the override in package.json to publish to npm."
);

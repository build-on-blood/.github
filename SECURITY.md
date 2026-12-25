# Security Policy

## Reporting a vulnerability

Please report security issues privately. Do not open public issues, pull requests, or Discussions for unpatched vulnerabilities.

- **GitHub Security Advisories:** open `https://github.com/build-on-blood/<repo>/security/advisories/new` for the affected repository.
- **Email:** `security@build-on-blood.org`

Include:

- The affected repository, commit, or release
- The Blood compiler version (`blood --version`), if relevant
- A minimal reproduction
- Expected versus observed behavior
- Any suggested fix, if you have one

Maintainers aim to acknowledge reports within 7 days and will coordinate disclosure with you.

## Supported versions

Unless a repository says otherwise, only the latest release of each repository receives security fixes.

## Scope

In scope:

- Capability-gate bypasses (code that performs an effect outside its declared `caps: [...]` ceiling)
- Negative controls that stop being rejected by the compiler
- Reproducible-build or receipt tampering
- Verification scripts that pass a project they should fail
- Leaked secrets or unsafe CI configuration

Out of scope:

- Vulnerabilities in the Blood compiler itself, which belong to the upstream Blood project
- Reports that require a compromised host or toolchain

## Honest boundaries

Blood capability ceilings constrain safe Blood code at compile time. They are not a replacement for OS-level sandboxing such as seccomp, namespaces, or containers when running untrusted host code or arbitrary foreign libraries.

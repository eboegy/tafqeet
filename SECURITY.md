# Security policy

## Supported versions

The latest released version receives fixes.

## Reporting a problem

Please do not open a public issue for a security problem. Use GitHub's private
reporting on this repository (Security tab, "Report a vulnerability"), or email
the maintainer at the address on the GitHub profile.

You will get an answer within a week. If the problem is confirmed, a fix and a
note in `CHANGELOG.md` follow.

## Scope

This library is pure Python with no dependencies, no network access and no file
access. The realistic problems are wrong output on unusual input, a crash, or a
value that silently changes. Those are welcome as normal issues; the form above
asks for the exact amount and the exact sentence you expected.

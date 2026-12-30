# Kimishimi release Senate

This repository's release work is organized into two review groups and a final Senate. Use these as review roles with explicit, inspectable decisions; never pretend that unrun autonomous reviewers have approved.

## Group A (collaborative, no publication rights)
- Developer: authors the next revision while preserving the existing example enumerations and edition sizes.
- Checker: independently tests permission text, uniqueness, byte sizes, build consistency, archive preservation and errors; repairs failures.
- Pleaser: resolves concrete Group B objections without weakening any user permission.

## Group B (four individual vetoes)
- Dictator: proofreads every word and flags obligations, ambiguities and restrictions.
- Paranoid: aggressively compares against zero-obligation and public-domain alternatives; insists on a detailed freedom matrix.
- Chief Dictator: checks every generated file and all release invariants; any unresolved defect blocks release.
- Chief Paranoid: searches for even theoretical ways a recipient might have fewer rights, especially patent retaliation and loss of direct grants.

## Senate
Each Group B reviewer submits specific objections or an explicit APPROVE. One objection means rejection and return to Group A with concrete fixes. No release is published without four approvals and verified editions. Preserve the historical vN archive. All editions must ship together: Standart (128,000 unique lines) and For GIT (14,210 unique lines, strictly below 999,990 bytes). Never alter or shorten the long enumerations. Do not touch the Duoray repository as part of a TKP release.

## Sources to compare
0BSD, MIT-0, Unlicense, CC0, WTFPL, Blue Oak, Apache-2.0, BSD-2-Clause-Patent, ISC, zlib, and any additional credible permissive or public-domain alternatives.

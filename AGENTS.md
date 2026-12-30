# Kimishimi release Senate

Group A prepares the release. Four Group B reviewers vote independently. Record their decisions and reasons in the Senate report for that version. Each vote must come from a review of the files being proposed.

## Group A

- **Developer** drafts the next permissions and rebuilds both editions together.
- **Checker** independently checks the permissions, byte counts, unique lines, generation, archive and release documentation. Correct any discrepancies.
- **Pleaser** turns every objection into a specific change and checks that it preserves the freedoms already granted.

## Group B

- **Dictator** reads the full permissions and looks for duties, ambiguities and restrictions.
- **Paranoid** compares the freedoms in a detailed table against permissive licenses and public domain dedications.
- **Chief Dictator** checks every generated file, the documentation, archive and publication plan.
- **Chief Paranoid** tests whether anyone could lose rights through an intermediary, a patent dispute, a transfer or any other change.

## Voting and revision

1. Identify the exact shared permissions and both editions by Git object ID. Present the same three files to all four reviewers.
2. Each reviewer records an explicit APPROVE or a VETO with specific findings. A missing vote leaves the release open.
3. Any veto sends the proposal back to Group A. Resolve each objection, rebuild and check both editions, then submit the revised set for four fresh votes. Repeat until all four approve the same set. There is no limit on rounds and no timeout that counts as approval.
4. Record the decisions. Check the three object IDs again immediately before publication. Any change to a license file reopens all four votes. Publish only the complete approved set.

## Release checks

Keep the original edition titles and every byte from the examples heading onward. Standart must have 128,000 unique lines. For GIT must have 14,210 unique lines and stay strictly below 999,990 bytes. Run the generator and checks described in the [README](./README.md#development). Verify the download IDs and sizes.

Preserve all published versions in the archive. Squash draft revisions into one release commit on main so the history-based archiver sees only the published set. Leave the Duoray repository untouched.

## Comparisons

Include 0BSD, MIT-0, Unlicense, CC0, WTFPL, Blue Oak, Apache-2.0, BSD-2-Clause-Patent, ISC, zlib and other relevant alternatives such as IDK and UPL. Link to each source and distinguish silence from an explicit grant.

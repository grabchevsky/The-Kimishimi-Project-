# Kimishimi v15 · Senate decisions

The [release procedure](./AGENTS.md) requires all four reviewers to approve the same permissions and both editions. The votes below are reviews by separate AI agents. They are recorded here by role.

## Round one · rejected

The [first proposal](https://github.com/grabchevsky/The-Kimishimi-Project-/commit/c7cf341831d1321dc0ca13bfcec4766f602a53aa) mixed two versions. All four reviewers vetoed it.

| Reviewer | Finding |
| --- | --- |
| Dictator | The opening left scope unclear and lost protection against unfair competition claims. Optional actions sounded mandatory. The narrower text also dropped revival of earlier releases. |
| Paranoid | Permission to relicense did not preserve the contributor's direct grant under multiple user-selected licenses. The patent text left named projects uncertain. |
| Chief Dictator | Standart still contained v14. The README used mismatched sizes and old download IDs. A merge retaining draft history could archive rejected drafts as releases. |
| Chief Paranoid | Transfers, other terms and intermediaries could narrow a grant. Patent coverage needed a definite scope for parts, combinations, independent implementations and named projects. |

## Round two · rejected

Group A restored the v14 protections and made direct grants independent of receiving a copy. The Developer rebuilt both editions. The Checker compared the outputs with the published files and archive. The Pleaser tightened the wording on grants, outputs and combinations to fit For GIT without shortening the examples.

The Dictator, Paranoid and Chief Dictator approved the revised set. The Chief Paranoid vetoed the proposal. The promise to refrain from asserting rights still referred only to rights a contributor could license. That left a gap if both the waiver and the license failed.

| File | Rejected Git object |
| --- | --- |
| Permissions | `f0b92fff1ed232b1863d584a0c2ee0c7f9e811be` |
| Standart | `48164d1624a724314f9b43ca63360e6074d2fd19` |
| For GIT | `2369ab76e6a9d5a9ab66b3cf998e135189c08095` |

## Round three · approved unanimously

Group A separated the nonassertion promise from the license. It now covers any rights in the work, including those that cannot be waived or licensed. All four reviewers received the rebuilt pair for a fresh vote.

| File | Lines | Bytes | Git object |
| --- | ---: | ---: | --- |
| [LICENSE.md](./LICENSE.md) | 13 | 3,128 | `378b95437f24a1fc7751bc67cb1c752c456fe909` |
| [Kimishimi-Standart.md](./Kimishimi-Standart.md) | 128,000 | 11,565,351 | `c69d4e0abbc9534cd6fd443f3be6e9e0234a5059` |
| [Kimishimi-For-GIT.md](./Kimishimi-For-GIT.md) | 14,210 | 999,986 | `47d4f1e0457f7f3518c7cd8d6f638e13c6028cc1` |

All three titles match [v14](https://github.com/grabchevsky/The-Kimishimi-Project-/commit/11ec165f6bd94ddbc964b44e9ef727d279987bfd). Lines 2–13 match across the three files. Each edition preserves every byte from line 14 onward. Every line is unique within its file. The [archive](./archive/README.md) has 34 historical texts, including all three originals from v14.

### Final votes

All four votes apply to the exact three Git objects above.

| Reviewer | Vote | Reason |
| --- | --- | --- |
| Dictator | APPROVE | All six wording objections are resolved. The text adds no recipient duties, preserves source privacy and makes credit optional. The final promise covers all changes and uncredited use. |
| Paranoid | APPROVE | The comparison below reflects the reviewed terms. Direct simultaneous license choices, private distribution and patent coverage through litigation remain available. |
| Chief Dictator | APPROVE | Both editions rebuild byte for byte from the v14 titles and examples with the new permissions. The sizes, download IDs and 34 archived texts match. A single squashed commit keeps rejected drafts out of the release history on main. |
| Chief Paranoid | APPROVE | The separate promise covers rights that cannot be licensed. Intermediaries cannot narrow the direct grants. Independent implementations and named projects are covered, even through a patent suit. |

## Freedom comparison

The comparison asks what happens when a user sells a modified build, keeps source private, omits a notice, picks other terms or faces a patent dispute. Each row describes the text for the material it covers. “Silent” means the text makes no express patent grant.

| Terms | What must travel with a copy? | Reuse, private changes and downstream choice | Patent scope and loss of rights |
| --- | --- | --- | --- |
| [Kimishimi v15](./LICENSE.md) | Nothing. No credit, link, text or source offer. | Public dedication plus independent direct permissions. Sell closed builds, omit notices or choose multiple licenses at once, even without a copy. | Present and future licensable claims on contributions, the work, parts, modifications, independent implementations, named projects and combinations. Filing suit leaves coverage intact. |
| [0BSD](https://opensource.org/license/0bsd) | Nothing. | Use, copy, modify and distribute for any purpose, including for a fee. | Silent. |
| [MIT-0](https://opensource.org/license/mit-0) | Nothing. | A copy holder can merge, sell and sublicense software and documentation. | Silent. |
| [Unlicense](https://unlicense.org/) | Nothing. | Public dedication of copyright plus permission to sell and distribute source or binaries, modified or unchanged. | Silent. |
| [CC0 1.0, §§1–4](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) | Nothing. | Waiver includes related, database, moral, likeness, privacy and unfair competition rights where applicable. The fallback license is nontransferable and excludes sublicensing. | Patents and trademarks are expressly outside CC0. |
| [WTFPL v2](https://www.wtfpl.net/about/) | Nothing for the work. A modified license document needs a different name. | Broad permission for any use. | Silent. |
| [IDK 0.0.3, publisher’s overview](https://www.idklaw.net/license/0.0.3/) | The dedication requires no notice. Duties depend on the fallback selected. | Public dedication with fifteen simultaneous fallback licenses. | The publisher describes a grant and nonassertion promise with defensive termination. |
| [Blue Oak 1.0.0](https://blueoakcouncil.org/license/1.0.0) | Give each recipient the license or link, even for part of the software. | Acceptance required. Broad contributor grants permit private changes. | Covers claims contributors can license now or later. Uncorrected notice failures can end the license after the written notice and cure period. |
| [Apache 2.0, §§2–6](https://www.apache.org/licenses/LICENSE-2.0) | Pass the license, flag changed files and preserve applicable notices and NOTICE attributions. | Allows sublicensing and different terms for changes, subject to redistribution rules. | Necessary claims on contributions alone or with the work. Specified patent suits, including covered counterclaims, end patent licenses for that work. |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | Retain the notice, conditions and disclaimer in source or accompanying binary materials. | Modified source or binary distribution permitted. | Present and future necessary claims on contributions and qualifying original combinations. Grant depends on compliance. No suit trigger stated. |
| [UPL 1.0](https://opensource.org/license/upl-1.0) | Include copyright plus the permission notice or a reference to UPL in copies or substantial portions. | Covers software, documentation and data. Allows sublicensing on other terms. | Owned or freely licensable claims covering unmodified software or designated larger works, including hardware. |
| [ISC](https://www.isc.org/licenses/) | Include the copyright and permission notices in every copy. | Use, modify and distribute with or without a fee. | Silent. |
| [zlib](https://www.zlib.net/zlib_license.html) | Keep the source notice, identify changed source and represent origin accurately. | Commercial and modified use allowed. Product credit is optional. | Silent. |
| [MIT](https://opensource.org/license/mit) | Retain copyright and permission notices in copies or substantial portions. | Allows private changes, sale, merging and sublicensing. | Silent. |
| [Boost 1.0](https://www.boost.org/LICENSE_1_0.txt) | Keep notices and the full statement except for qualifying machine-executable object code. | Software and documentation may be used, modified and redistributed. | Silent. |
| [ODC PDDL 1.0](https://opendatacommons.org/licenses/pddl/1-0/) | Nothing. | Dedication, waiver and sublicensable fallback for covered databases or contents. Changes can stay private. | Patents and marks excluded. |
| [SQLite dedication](https://www.sqlite.org/copyright.html) | Nothing for the deliverable code and documentation. | Public domain. Some development tools have separate terms. | Silent in the dedication. |

## Cases that changed the decision

- **An unmarked binary.** A distributor can ship a paid binary without attaching Kimishimi. The recipient still gets the original contributions directly and can select several licenses at once. The distributor chooses the terms for its additions.
- **A compatible implementation.** Someone working from a specification can receive the grant without obtaining a copy. It includes claims the contributor can license that cover independent implementations, even when those claims do not cover the original alone.
- **A driver and a device.** If a contributor names an entire device for patent coverage, the grant includes licensable claims on that device, including claims outside the driver alone. The user has no duty to name a device.
- **A discontinued project.** A transfer, a new release or a closed service cannot cut back the Kimishimi grants. A recipient can restore an old version and run a competing service. Reuse alone gives the contributor no unfair competition claim.
- **A patent suit.** Filing an infringement suit leaves the Kimishimi grant in effect for each covered patent’s lifetime.

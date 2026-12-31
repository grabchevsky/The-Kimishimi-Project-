# Kimishimi v16 · Senate decisions

## Files under review

Both editions use the same permissions in lines 2–13. Each keeps its original title and every byte from the examples heading on line 14. All lines within each edition are distinct.

| File | Lines | Bytes | Git object |
| --- | ---: | ---: | --- |
| [LICENSE.md](./LICENSE.md) | 13 | 3,130 | `b7c9be876c3ddee00bebafbb0d64d355e459050c` |
| [Kimishimi-Standart.md](./Kimishimi-Standart.md) | 128,000 | 11,565,353 | `85e8062f794e46affaef10e3493cf2d9e271d4a4` |
| [Kimishimi-For-GIT.md](./Kimishimi-For-GIT.md) | 14,210 | 999,988 | `3b26ddf5ff5c5c0a2bcd665f1fdc03effca9c7d4` |

The [archive](./archive/README.md) contains 37 historical texts. The three v15 entries preserve the original Git objects from [the v15 release](https://github.com/grabchevsky/The-Kimishimi-Project-/commit/629b16ff868292f5895016bef6e93be82fc649a5).

## Review

The first proposal received an APPROVE from the Dictator and a VETO from the Chief Paranoid. Its waiver referred only to each contributor’s own contribution. This could miss a right in the compilation or a right later acquired in another part. Review stopped at the veto. Group A restored the work-wide waiver and regenerated both editions. The rejected objects were `64776a25aa05504e697948c763cfcb5001f83d5c`, `4a1fbb757c1e51c0f6d8b4e19b7e66fa37089650`, `5effe770ef32aec6af118cfdd099f41f54bd70ad` in the order shown above.

Four AI reviewers assessed the same three files under the [release procedure](./AGENTS.md).

| Reviewer | Vote | Finding |
| --- | --- | --- |
| Dictator | APPROVE | The revised waiver covers rights in the entire work. Both editions preserve the v15 permissions and add no recipient duties. |
| Paranoid | APPROVE | The text covers the rights listed in UPD, including marks on competing products and disclosure of trade secrets included in the work. Transfer and direct license choice carry no notice or source requirement. |
| Chief Dictator | APPROVE | Both editions rebuild byte for byte. README downloads and sizes match. All three archived originals match v15, and all 37 entries and their links check out. The release fits in one commit. |
| Chief Paranoid | APPROVE | The waiver reaches rights acquired later in other parts of the work. Direct grants and the independent promise against asserting rights protect reuse through intermediaries, transfers, shutdowns and patent disputes. |

## Where v16 goes further

We compared the permissions in [UPD 1.5.2, §§1–3, as published by its author on 7 August 2026](https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2026-August/022592.html) with [Kimishimi v16](./LICENSE.md). Both let a recipient sell a changed copy without attaching anything. The differences below concern what each contributor expressly gives or promises. Silence leaves a question open.

| Test | UPD 1.5.2 | Kimishimi v16 |
| --- | --- | --- |
| Publish a competing fork under the original name | §1 names trademarks and trade dress. §2 covers commercial use. | Contributors expressly allow keeping, changing or dropping names, marks, logos and trade dress even on a competing product. The waiver also lists service marks. |
| Reuse information released with the project | §1 names trade secrets. | Contributors expressly permit both use and disclosure of trade secrets in the work. The release determines which material is covered. |
| Register a design or trademark after publication | §§1–2 cover present and future rights. | The waiver covers present and future rights wherever possible. The independent license covers rights available now or later. A transfer cannot narrow the grants. |
| Modify the license itself | §1 extends the same grants to the license document. | The license text, name and examples are all covered. A modified text can keep its name. |
| Remove a technical limit | §1 includes circumvention rights. | The waiver includes rights against circumvention. Users may remove or bypass limits contributors control on their copies and share tools for doing so. |
| Waiver fails or only works in part | §2 provides an unconditional fallback for jurisdictions that do not recognize dedication or waiver. | The transferable license applies from the start. Each contributor separately promises never to assert rights in the work against the user. |
| Sell, outsource or transfer | §2 expressly permits commercial use, making, modification, redistribution, sublicensing and transfer. | The opening license is transferable. Users can hire a factory, arrange third-party sales, import, export and sublicense on any terms. |
| Receive an unmarked binary or work from a specification | §2 permits sublicensing. It does not spell out license choice without a copy. | Direct grants apply even without a copy. Pick several licenses at once, switch later or pass on the work without terms. Everyone keeps their own grants. |
| Write a compatible implementation or combine devices | §§1–2 cover patents, including later rights. | The patent grant expressly reaches claims covering independent implementations, modifications, parts, named larger projects and combinations, including each on its own. |
| Bring a patent suit | §2 describes the fallback as non-terminable and irrevocable. | The patent grant expressly survives infringement suits for the life of each covered patent. Neither text specifies a litigation penalty. |
| Lose the original download or receive a takedown | No express promise to retract a request. | Anyone can mirror or revive a release. Contributors promise to retract requests to block, remove or demonetize permitted uses. |
| Keep changes private | No source offer required. | Even the first publisher may keep source, scripts and changes private. Reuse alone gives contributors no share of additions, outputs or revenue. |

Section 3 of UPD concerns warranties and liability. It adds no permission to reuse a work. For recipients, the clearest additional commitments in v16 are direct license choice without a copy, explicit coverage of independent implementations and withdrawal of takedown requests.

## Other licenses

The comparisons below use each linked text or the publisher’s description where indicated. “Silent” means the text contains no express patent grant.

| Terms | What must travel with a copy? | Reuse, private changes and downstream choice | Patent scope and loss of rights |
| --- | --- | --- | --- |
| [Kimishimi v16](./LICENSE.md) | Nothing. No credit, link, text or source offer. | Public dedication, transfer and independent direct permissions. Sell closed builds, omit notices or choose multiple licenses at once, even without a copy. | Express patent waiver where possible. Grant for present and future licensable claims on contributions, the work, parts, modifications, independent implementations, named projects and combinations. Filing suit leaves coverage intact. |
| [0BSD](https://opensource.org/license/0bsd) | Nothing. | Use, copy, modify and distribute for any purpose, including for a fee. | Silent. |
| [MIT-0](https://opensource.org/license/mit-0) | Nothing. | A copy holder can merge, sell and sublicense software and documentation. | Silent. |
| [Unlicense](https://unlicense.org/) | Nothing. | Public dedication of copyright plus permission to sell and distribute source or binaries, modified or unchanged. | Silent. |
| [CC0 1.0, §§1–4](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) | Nothing. | Waiver includes related, database, moral, likeness, privacy and unfair competition rights where applicable. The fallback license is nontransferable and excludes sublicensing. | Patents and trademarks are expressly outside CC0. |
| [WTFPL v2](https://www.wtfpl.net/about/) | Nothing for the work. A modified license document needs a different name. | Broad permission for any use. | Silent. |
| [IDK 0.0.3, publisher’s overview](https://www.idklaw.net/license/0.0.3/) | The dedication requires no notice. Duties depend on the fallback selected. | Public dedication with fifteen simultaneous fallback licenses. | The publisher describes a grant and nonassertion promise with defensive termination. |
| [Blue Oak 1.0.0](https://blueoakcouncil.org/license/1.0.0) | Give each recipient the license or link, even for part of the software. | Acceptance required. Broad contributor grants permit private changes. | Covers claims contributors can license now or later. Uncorrected notice failures can end the license after the written notice and cure period. |
| [Apache 2.0, §§2–6](https://www.apache.org/licenses/LICENSE-2.0) | Pass the license, flag changed files and preserve applicable notices and NOTICE attributions. | Allows sublicensing and different terms for changes, subject to redistribution rules. | Necessary claims on contributions alone or with the work. Specified patent suits, including covered counterclaims, end patent licenses for that work. |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | Retain the notice, conditions and disclaimer in source or accompanying binary materials. | Modified source or binary distribution permitted. | Present and future necessary claims on contributions and qualifying original combinations. Grant depends on compliance. No suit trigger stated. |
| [UPL 1.0](https://opensource.org/license/upl-1-0) | Include copyright plus the permission notice or a reference to UPL in copies or substantial portions. | Covers software, documentation and data. Allows sublicensing on other terms. | Owned or freely licensable claims covering unmodified software or designated larger works, including hardware. |
| [ISC](https://www.isc.org/licenses/) | Include the copyright and permission notices in every copy. | Use, modify and distribute with or without a fee. | Silent. |
| [zlib](https://www.zlib.net/zlib_license.html) | Keep the source notice, identify changed source and represent origin accurately. | Commercial and modified use allowed. Product credit is optional. | Silent. |
| [MIT](https://opensource.org/license/mit) | Retain copyright and permission notices in copies or substantial portions. | Allows private changes, sale, merging and sublicensing. | Silent. |
| [Boost 1.0](https://www.boost.org/LICENSE_1_0.txt) | Keep notices and the full statement except for qualifying machine-executable object code. | Software and documentation may be used, modified and redistributed. | Silent. |
| [ODC PDDL 1.0](https://opendatacommons.org/licenses/pddl/1-0/) | Nothing. | Dedication, waiver and sublicensable fallback for covered databases or contents. Changes can stay private. | Patents and marks excluded. |
| [SQLite dedication](https://www.sqlite.org/copyright.html) | Nothing for the deliverable code and documentation. | Public domain. Some development tools have separate terms. | Silent in the dedication. |

# THE KIMISHIMI PROJECT

**KIMISHIMI v18** · Two editions, the same freedoms, released together.

**«ВСЕ СТОЛИКИ ЗАРЕЗЕРВИРОВАНЫ»**

Take a function, fork the project or build a competing product. Change it, sell it, keep your code private or share everything. The author’s role is solely that of a developer. You and everyone else have the same right to decide what to build and publish.

## Available editions

| Edition | Pick it for | Lines | Size |
| --- | --- | ---: | ---: |
| [**For GIT**](./Kimishimi-For-GIT.md) | A smaller file for your repository | 14,210 | 999,977 bytes |
| [**Standart**](./Kimishimi-Standart.md) | The complete collection of examples | 128,000 | 11,565,342 bytes |

After their titles, both files have the same [permissions](./LICENSE.md). The lists illustrate what you can do. They add no conditions. **Standart** is the official spelling, and **For GIT** keeps the familiar `(k)`.

## Add Kimishimi to your repository

**Быстрый старт.** Скачай [For GIT](./Kimishimi-For-GIT.md) или [Standart](./Kimishimi-Standart.md), назови файл `LICENSE.md` и положи его в корень репозитория. Достаточно одного файла. Обе редакции дают одинаковые свободы.

### On GitHub

1. Open **For GIT** or **Standart** above. Click **Download raw file**. The download works even when GitHub skips the preview.
2. Rename the downloaded file to `LICENSE.md`. In your project, open **Add file → Upload files** at the repository root.
3. Upload the file and select **Commit changes**. If only part of your project uses Kimishimi, name that part in your README.

If you already have a license file, decide which files the new edition covers before replacing anything. Keep earlier releases and third-party terms separate.

### In a terminal

From the root of an unlicensed project, run **one** command with curl 7.83 or newer. Each command downloads the exact current file by its Git object ID. The file stays the same when TKP releases a new version.

**For GIT**

```sh
curl -fL --no-clobber --remove-on-error -o LICENSE.md -H "Accept: application/vnd.github.raw+json" https://api.github.com/repos/grabchevsky/The-Kimishimi-Project-/git/blobs/0e7eabcb276ba4472590d04b69ae84e5984f7029
```

**Standart**

```sh
curl -fL --no-clobber --remove-on-error -o LICENSE.md -H "Accept: application/vnd.github.raw+json" https://api.github.com/repos/grabchevsky/The-Kimishimi-Project-/git/blobs/c0bbeecf1b551ae8b4b5d884f96ccb7b22fd4608
```

On Windows PowerShell, use `curl.exe`. If `LICENSE.md` exists, curl saves the download under a numbered name. Check the file you want to publish before committing.

```sh
git add -- LICENSE.md
git commit -m "Use Kimishimi v18" -- LICENSE.md
git push
```

You can also add a line to your README. For example, if you chose For GIT, use the following line.

```md
This project uses [Kimishimi For GIT v18](./LICENSE.md).
```

## What changed in v18

**The author is solely the developer.** The people who release a project under Kimishimi reserve no exclusive rights, ownership or control over it. Each gives up every right they can waive and grants everyone the same freedoms directly. Where a right survives, the developer promises never to use it against you.

**You decide what to build.** Suppose the original developer rejects your changes and closes the repository. You can publish the project under its existing name, choose a new direction and sell your builds. You need no vote, approval or signature from the developer or other users. They remain free to do the same. You owe the developer no credit, royalties or share of your changes.

**По-русски.** Автор выступает только как разработчик. Все права, которые даёт Kimishimi, в равной мере принадлежат каждому. Любой может продолжить проект, изменить его, выпускать свои версии и продавать их без согласования с автором или другими пользователями.

## What changed in v17

**Stronger fallback for freedom.** If the public-domain dedication or a waiver is ineffective, an unconditional, irrevocable license independently covers the same use from the original release date. If any clause is ineffective, remaining grants survive. No credit, notices, publication, registration or acceptance required. Contributors cannot waive anyone else's rights.

The v17 [permissions](./archive/LICENSE/2026-12-31-1e1fef1cc614.md) and [For GIT](./archive/Kimishimi-For-GIT/2026-12-31-ae54bac26d2f.md) included this fallback. [Standart](./archive/Kimishimi-Standart/2026-12-31-c2af9326639a.md) still carried the v16 wording. Both v18 editions include the fallback.

## What changed in v16

**The name can travel with the fork.** If the release includes a name, logo or distinctive packaging, you may keep it, change it or drop it, even on a competing product. You may use or disclose trade secrets included in the work. The same freedoms cover the Kimishimi text, its name and its examples. You may edit the license and keep its name.

**A later registration changes nothing.** Suppose a contributor registers a mark after releasing a project. The waiver covers present and future rights wherever possible, including trademarks, service marks, trade dress, trade secrets, patents and rights against circumvention. Each contributor also gives you permission independently, from the start. You may transfer that permission or sublicense the work.

**You can keep building.** A device maker can use a published design, commission a factory to make it and ship under the original name. Someone else can implement its protocol from the specification without ever receiving the original code. The patent grant covers both cases for claims that the contributor can license, even through a patent dispute.

Open the original v15 [permissions](./archive/LICENSE/2026-12-30-629b16ff8682.md), [For GIT](./archive/Kimishimi-For-GIT/2026-12-30-629b16ff8682.md) and [Standart](./archive/Kimishimi-Standart/2026-12-30-629b16ff8682.md).

## What changed in v15

**You get permission directly, even without a copy.** You can write a compatible implementation from a specification. An intermediary cannot narrow your Kimishimi rights by changing the terms on a copy. You can choose several licenses at once and change your choice later.

**Patent coverage follows what you build.** A contributor may hold a claim that covers a modification or an independent implementation alone. The grant now expressly includes those claims, as well as claims covering combinations. Patent litigation still leaves the grant intact.

**You decide what to share.** The permissions explicitly cover code, documentation and data. You can keep your additions and outputs private. The public domain dedication now also addresses privacy, publicity and unfair competition rights that contributors can waive in the work.

Open the original v14 [permissions](./archive/LICENSE/2026-12-30-11ec165f6bd9.md), [For GIT](./archive/Kimishimi-For-GIT/2026-12-30-11ec165f6bd9.md) and [Standart](./archive/Kimishimi-Standart/2026-12-30-11ec165f6bd9.md).

## What changed in v14

**The author is just another user.** Creating the project gives the author no extra rights under Kimishimi. They cannot veto your fork, demand credit, collect royalties or claim patent rights through authorship. You can criticize their decisions, ignore their roadmap and take the project in a completely different direction.

**Everyone chooses what to share.** In v13, the first publisher promised to offer editable source and build scripts. In v14, the first publisher and everyone downstream make that choice for themselves. Distributing binaries, running a paid service or using a private fork at work creates no duty to publish code. Earlier releases keep their original terms.

**You can rebuild what you use.** If the original developer stops supporting an app, you can study its format, write a compatible client, run your own server and move your data. You can repair or emulate your copy, sign your own builds and share tools to remove technical limits the contributor controls on your copy.

**You can make and ship products.** The patent grant explicitly includes exporting products and arranging for others to sell them for you. It covers independent implementations and survives a patent dispute.

## How the permissions work

You may omit credit, links, notices and the license text when reusing the work. You can stay anonymous. Reuse alone gives contributors no claim to your additions, output or revenue, even if your product competes directly with theirs.

### Every recipient chooses independently

Say a company puts a Kimishimi library in a paid app and ships the app without the license file. You still get permission directly from the people who released the library. You can take that library, change it and ship it on terms you choose. The company chooses how to license its own additions. You choose how to license yours.

You can use the original parts under Kimishimi or choose one or several other licenses at once. You can change your choice later. If one permission ends or fails, the others stand. Everyone else keeps their own Kimishimi permissions.

### If a release disappears

You can keep a mirror online, restore the last release or continue a fork after the original project closes. We promise never to use our rights to block, remove or demonetize a permitted use. If we make such a request, we will withdraw it.

### Public domain and patents

Each contributor dedicates their work to the public domain wherever possible. Where rights remain, the same freedoms apply. Each permission stands on its own, extends to rights the contributor acquires later and stays in place when those rights change hands.

Each contributor grants the patent claims they can license now or later that cover their contribution, the work, its parts, modifications or independent implementations, alone or in any combination. The grant lasts for the life of each patent, even if you file a patent claim yourself.

#### Optional coverage for a larger project

A contributor can explicitly extend the patent grant to an entire software or hardware project. For example, someone releasing a display driver can name a specific e-reader model for patent coverage. Their grant then includes claims they can license that cover the reader as a whole, even when those claims do not cover the driver alone.

Each contributor decides which projects to name for their own grant. You can use the driver without naming a project, asking permission or including a notice.

## Historical releases

[v13](./archive/LICENSE/2026-12-30-dd4fcddbd05a.md) included a source offer in Standart and For GIT. Its separate [For Services text](./archive/Kimishimi-For-Services/2026-12-30-dd4fcddbd05a.md) remains in the archive for projects that chose it.

[v12](./archive/LICENSE/2026-12-30-b42797cfd121.md) added optional patent coverage for larger projects and protected reuse against claims of unfair competition based on reuse alone.

[v10](./archive/LICENSE/2026-12-30-37f460fd1004.md) introduced independent license choice. [v11](./archive/LICENSE/2026-12-30-f8890c513095.md) made simultaneous use explicit and added the promise to withdraw mistaken takedown requests.

[Browse the complete archive](./archive/README.md) for earlier Kimishimi releases and their shared permissions.

- [v1 · 424-line edition](./archive/Kimishimi-424-lines.md)
- [v2 · 2,389-line edition](./archive/Kimishimi-2389-lines.md)
- [v3 · 3,789-line edition](./archive/Kimishimi-3789-lines.md)
- [v4 · 128,000-line edition](./archive/Kimishimi-128000-lines.md)

**v5** introduced [Standart](./archive/Kimishimi-Standart/) and [For GIT](./archive/Kimishimi-For-GIT/). The [shared permissions](./archive/LICENSE/) have their own file starting with **v6**. Texts from the same release share a version number.

## What makes Kimishimi different?

A single permission covers a fork that runs on a satellite and one that runs on a toaster. Kimishimi takes the time to name both.

- `USE THIS CODE ON A SATELLITE`
- `USE THIS CODE ON A TOASTER`
- `ПЕЧАТЬ СЪЕДЕНА КОТОМ`

Every new example should add a distinct way to use the work. The longer the list gets, the more important it is to keep the permission at the top easy to read.

## Development

Standart and For GIT move together. To change the shared permissions, edit `LICENSE.md`, then run the two commands below from the TKP repository root.

```sh
python3 .github/scripts/editions.py --write
python3 .github/scripts/editions.py
```

The first command updates both openings and preserves each title and example list. The second checks that both match, all lines are distinct and For GIT stays below 999,990 bytes. Commit both editions and the shared text together. Update the download IDs above with `git hash-object Kimishimi-For-GIT.md Kimishimi-Standart.md` for each new release.

**KIMISHIMI Big-L** remains on the roadmap with a target of **28 million lines**.

## Relationship to other projects

You can copy and adapt the license texts in this repository under the [shared permissions](./LICENSE.md). Your software follows the edition you select for it.

Each project chooses its own edition and upgrade schedule.

**DO WHAT YOU WANT.**

**THE KIMISHIMI PROJECT — INDEPENDENT. ACTIVE. NOT EXPERIMENTAL.**

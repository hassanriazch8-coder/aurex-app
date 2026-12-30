# Sovaurex: a local AI assistant that can actually use your computer

Sovaurex is a desktop app that puts an AI agent on your own machine and gives it hands. It can read your
screen, move your mouse, type, work in the apps you already use, run commands, edit files and keep notes
about your work. It runs on your computer, with your own Anthropic API key, and it is built on Claude Code.

Nothing is stored on anyone else's server. There is no Sovaurex account, no sign-up and no telemetry. The only
thing that leaves your machine is the question you ask, which goes to Anthropic under your own key, the same
way it would if you used Claude yourself.

**[Download for Windows](https://github.com/hassanriazch8-coder/aurex-app/releases/latest)** &nbsp;·&nbsp;
[Website](https://hassanriazch8-coder.github.io/aurex-app/) &nbsp;·&nbsp;
[Install guide](docs/install-windows.md) &nbsp;·&nbsp;
[What it can do](docs/guide.md) &nbsp;·&nbsp;
[FAQ](docs/faq.md)

Free to try: chat and your files, thirty answers a week, no licence key and no card. You still bring your own
Anthropic key or Claude plan, on every plan including Free.

---

## Why this exists

Chat windows are good at answering and bad at doing. You still copy the answer out, open the app yourself,
click the thing yourself and type it in yourself. Sovaurex closes that gap on the machine you already work on.
You ask for the outcome, and it does the steps where it can, at a human pace, in front of you, and stops the
moment you touch the mouse.

It is not a browser extension and not a website. It is an app with a window, a file tree, a code editor, a
terminal and a set of pages for the work it keeps track of.

## What it can do

| | |
|---|---|
| **Chat** | Ask for work, not just answers. It reads and writes files in one folder you choose, and nowhere else. |
| **Hands** | Real mouse and keyboard control, at human pace. Per-app permissions from Never to Full. It stops the instant you move the mouse and only starts again when you say so. |
| **Eyes** | Local screen context, so it knows what you were doing without being told. Reads the window in front through the accessibility layer, falls back to reading a picture. Skips private windows. Nothing leaves the machine. |
| **Files and editor** | A real file tree and a real code editor in the window. |
| **Terminal** | A shell in the app, in your work folder. |
| **Memory** | What it learns about how you work, in plain text you can read and delete. |
| **Automations** | Scheduled jobs and background work, each with its own switch. |
| **Ears** | Reads voice notes and audio in English and Urdu, locally. |
| **Flow** | Hold a key and talk, and your words land in whatever you were typing in. |
| **Clients, Leads, Departments** | The pages for running an agency: who you work for, who you are talking to, and what each part of the business is doing. |

Not every page is on every platform yet. See [platform support](#platform-support) below before you
download.

## Platform support

This matters more than a feature list, so it is stated plainly. Sovaurex was built on Linux and the Windows
build is new.

| | Linux | Windows |
|---|---|---|
| Chat, files, code editor, memory, settings | Yes | Yes |
| Hands, the mouse and keyboard control | Yes | Yes, tested on a real Windows desktop |
| Eyes, the screen context | Yes | Yes, tested on a real Windows desktop |
| Flow, hold a key and talk | Yes | In it, not yet confirmed on a real PC |
| Ears, reads voice notes | Yes | In this build, not yet confirmed on a real Windows PC |
| Built-in terminal | Yes | In this build, not yet confirmed on a real Windows PC |
| Backups, the phone link, meetings | Yes | In this build, not yet confirmed on a real Windows PC |
| The built-in browser | Yes | In this build, not yet confirmed on a real Windows PC |

Everything marked "not yet confirmed" is in the Windows build and passes on GitHub's Windows machine, but
that machine has no microphone and nobody pressing a key, so none of it is claimed as confirmed until a
person has used it on a real PC.

- **Windows:** Windows 10 or 11, 64-bit. An installer, or the single .exe.
- **Linux:** Zorin OS 18 or Ubuntu 24.04, 64-bit, Python 3.12. Packaged installer, not yet in this release.

## Getting started

1. [Download the installer](https://github.com/hassanriazch8-coder/aurex-app/releases/latest),
   the file that starts `Sovaurex-Setup`, and run it. It asks for nothing an administrator has to approve, shows you the
   licence and the privacy policy, and installs for your account only. The single `Aurex.exe` is in the same
   release if you would rather run it from a folder with nothing installed.
2. It opens on its Setup page.
3. Press **Install Claude Code**. Sovaurex drives Claude Code, so without it Sovaurex cannot think. It is fetched
   from Anthropic, about 317 MB, and checked against Anthropic's own checksum.
4. Add your own Anthropic API key, or sign in to the Claude plan you already pay for.
5. Choose the one folder Sovaurex is allowed to touch.
6. For Flow and Ears, press **Install speech** on the same page. About 350 MB: the speech program and its
   models, so that what you say is read on your own machine and never uploaded.
7. Switch on what you want and read the six short lessons on that page.

Full steps, including what Windows SmartScreen will say and why: **[install guide](docs/install-windows.md)**.

## What it costs

A subscription, monthly or yearly. A year costs ten months. Free stays free, with no card and no account.

| Plan | Price | Computers | What opens |
|---|---|---|---|
| **Free** | $0 | 1 | Chat, your files, the built-in browser, Flow and meetings. Thirty answers a week. |
| **Starter** | $19 | 1 | Everything in Free, plus the code editor, proof, undo, task lists, handoff, health checks, token reporting, memory, logins and usage. |
| **Pro** | $59 | 2 | Everything in Starter, plus Eyes, Ears, speaking, Automations, jobs, content, site checks, the backup brains and many chats at once. |
| **Agency** | $149 | 5 | Everything in Pro, plus Hands, Clients, Leads, Departments, backups and the phone link. |

The AI itself is billed to you by Anthropic, directly, under your own key. Sovaurex takes no cut and adds no
markup, and bills you at Anthropic's own prices.

A licence key is tied to one computer and is checked on your machine. Nothing of yours is uploaded to
check it, so Sovaurex keeps working with no internet except for the AI itself. This version never contacts
this website: there is a part of Sovaurex that can read one small public settings file saying what your
licence opens, and in the build you can download it is switched off and has no address to ask.

**To buy:** email **hassanriazch@gmail.com** with the plan you want. Card checkout is being set up and this
page will carry the link when it is live.

## Your data

- No Sovaurex account, no sign-up, no telemetry, no crash reports, no analytics.
- Your files, chats and notes stay in folders on your computer.
- The only thing sent anywhere is the text of your question, to Anthropic, under your own key.
- Eyes keeps what it sees in a local database that is never backed up, deletes it after seven days, and
  blanks out card numbers, ID numbers, one-time codes and keys before anything is written down. It never
  looks at password managers, banking windows, private browsing or sign-in prompts.
- Hands never types on LinkedIn and never presses send on a proposal. You do that.

The full privacy policy and licence agreement ship inside the app and are readable on its Setup page with no
internet.

## Frequently asked questions

**Do I need to pay for Claude as well?**
You need either an Anthropic API key or a Claude plan. Sovaurex uses yours. It does not resell AI.

**Does it work offline?**
The app, your files and the licence check work with no internet. The thinking does not, because that is
Anthropic's model answering.

**Is my screen being uploaded?**
No. Eyes reads your screen on your machine and keeps what it finds on your machine. Pictures are held in
memory, not saved.

**Can it click things in my bank or my password manager?**
Eyes refuses to look at those windows at all. Hands has a per-app permission list that starts at Never.

**Is the source code here?**
No. Sovaurex is a paid product and this repository holds the release and the documentation.

**What is it built on?**
Claude Code, by Anthropic.

More in the **[FAQ](docs/faq.md)**.

## Documentation

- [Install on Windows](docs/install-windows.md)
- [The guide: every page and what it is for](docs/guide.md)
- [FAQ](docs/faq.md)
- [Licence agreement](LICENCE-AGREEMENT.md)

## Licence

Sovaurex is proprietary software. Using it means accepting the [licence agreement](LICENCE-AGREEMENT.md). The
open-source components inside it keep their own licences, and their full texts ship with the app.

---

Made by Hassan Riaz. Questions, bugs and anything that looked wrong: **hassanriazch@gmail.com**.

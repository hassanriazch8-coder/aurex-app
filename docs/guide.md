# The Sovaurex guide

What each part of Sovaurex is for, and how to use it. Read the first two sections before anything else. The
rest you can come back to.

- [How to think about it](#how-to-think-about-it)
- [Stopping it](#stopping-it)
- [The work folder](#the-work-folder)
- [Chat](#chat)
- [Files and the editor](#files-and-the-editor)
- [Hands: mouse and keyboard](#hands-mouse-and-keyboard)
- [Eyes: screen context](#eyes-screen-context)
- [Memory](#memory)
- [Automations and jobs](#automations-and-jobs)
- [Ears and Flow: voice](#ears-and-flow-voice)
- [Clients, Leads and Departments](#clients-leads-and-departments)
- [Settings worth changing](#settings-worth-changing)
- [What it costs to run](#what-it-costs-to-run)

## How to think about it

Sovaurex is not a chat window with extras. The useful way to use it is to ask for an outcome and let it work
out the steps.

A chat window answer looks like "here is how to rename those files". Sovaurex renames them, tells you what it
changed, and lets you undo it.

Three habits make it much better:

1. **Say what you want, not how.** "Sort the invoices in this folder by client into subfolders" beats a list
   of instructions.
2. **Tell it when it is wrong, immediately.** It applies corrections straight away and remembers them.
3. **Give it the real thing.** Point it at the actual folder, the actual file, the actual window. It is
   built to work on real material, not on descriptions of it.

## Stopping it

This is the first thing to learn, so it comes before the features.

- **Move the mouse.** If Sovaurex is driving the screen, any real movement from you stops it dead. It will not
  start again until you tell it to.
- **Say or type stop.** It drops what it is doing.
- There is a keyboard shortcut to mute the voice side, shown on the Settings page.

It is designed to be interrupted. You will not break anything by stopping it in the middle.

## The work folder

Sovaurex can read and write inside exactly one folder, which you choose on the Setup page, and nowhere else.

Choose a real project folder. Do not point it at your whole drive or your user folder. If it needs
something from somewhere else, it will ask you to move it in.

Everything it writes goes there, next to your own files, as normal files you can open in anything.

## Chat

The main screen. Ask for work in plain English or Urdu.

What is worth knowing:

- **Changes and Undo.** When it edits files, it shows what changed and gives you one button to put it back.
- **Proof.** For work where the result matters, it shows the evidence: the command it ran, the output, the
  file as it now stands.
- **Task lists.** Longer jobs appear as a list of steps you can watch it work through.
- **Many chats at once** on Pro and above, so a long job can run while you start another.
- **Handoff.** Hand a job to a fresh session with its context intact, which matters because long chats get
  expensive.

## Files and the editor

A real file tree and the Monaco editor, the same editor as VS Code, inside the window. Open a file, change
it, save it. Sovaurex sees the same files you do.

This is here so you do not have to leave the app to check what it did.

## Hands: mouse and keyboard

Hands is real control of your mouse and keyboard, at human pace. It is how Sovaurex works in apps that have no
API: a desktop program, a website you are signed in to, anything on your screen.

**Permissions are per app and start at Never.** On the Hands page you set each app from Never to Full and
set the pace. Sovaurex cannot change that page itself.

**What it will not do, by design:**

- It never types on LinkedIn. It can read and scroll there, nothing more.
- It never presses the final send on a proposal or an application. It fills the form; you press the button.
- It stops the instant you move the mouse.

**Reading the screen.** Hands can find a button by name, list everything in the window, and read what is on
screen, either through the accessibility layer that screen readers use or by reading a picture of the
window. On Windows it uses UI Automation and the OCR built into Windows, so there is nothing to install.

Hands is on the Agency plan.

## Eyes: screen context

Eyes gives Sovaurex context about what you are doing, so you do not have to explain it every time. You ask
"what is wrong with this" and it already knows which window you are looking at.

How it works, and the limits, because this is the part people reasonably worry about:

- It reads the window in front through the accessibility layer, which needs no picture. When an app shares
  nothing that way, it reads a picture of that window instead.
- The newest picture is kept **in memory only**, never written to disk.
- What it writes down is which app and window was in front, where you clicked and the word under the click,
  and that you typed in a window, as a count. **Never which keys.**
- It blanks out card numbers, account numbers, ID numbers, one-time codes, passwords and API keys before
  anything is stored.
- It **never looks** at password managers, banking and payment windows, private browsing, or sign-in and
  password prompts.
- Its history lives in a local database that is never backed up and is deleted after seven days.
- You can pause it for a set time, switch it off, or make it forget the last hour or everything, from the
  Eyes page.

Eyes is on the Pro plan.

## Memory

What Sovaurex has learned about how you work: your preferences, the corrections you have given it, the ongoing
state of projects.

It is plain text and you can read and delete any of it on the Memory page. Nothing in there is hidden from
you.

## Automations and jobs

Scheduled and background work. Each timer and service has its own switch, and there is one switch that
pauses everything.

Use it for the things you would otherwise forget: a nightly backup, a weekly report, a check that runs when
you are not watching.

The Jobs page shows what is queued, running and finished.

## Ears and Flow: voice

**Ears** reads voice notes and audio files, in English and Urdu, on your machine. Point it at a WhatsApp
voice note and ask what was said. It can also speak back.

**Flow** is dictation that works everywhere: hold a key, talk, and your words land in whatever you were
typing in, in any app. It is in the Free plan.

Both run locally. Audio does not leave your computer.

Ears is on the Pro plan. Flow is free.

## Clients, Leads and Departments

The pages for running a business rather than a project.

- **Clients:** who you work for, what you are doing for them, what has been billed.
- **Leads:** who you are talking to, where that conversation got to, and what to say next.
- **Departments:** what each part of the business is doing, for when there is more than you.

These are on the Agency plan.

## Settings worth changing

- **The work folder.** The single most important setting. Covered above.
- **Lid closed.** What happens when you shut the laptop: sleep as usual, stay awake while plugged in, or
  stay awake either way. Set this if you want long jobs to survive you closing the lid.
- **Which parts are on.** Everything is off until you turn it on. Turn on what you will actually use.
- **Pace.** How fast Hands moves. Slower is easier to watch and easier to stop.

## What it costs to run

Sovaurex itself is a subscription, monthly or yearly. The AI is billed to you by Anthropic, under your own
key, with no cut and no markup from Sovaurex.

Sovaurex is built to keep that second bill down. From 60 per cent of your weekly allowance, hard jobs drop
from Opus to Sonnet; from 85 per cent, everything goes to Haiku until the week turns over. Say "urgent" or
pin a speed and it stays where you put it. Anthropic's list price for Opus 5.5 is $4 and $20 per million
tokens in and out, and for Haiku 5.5 it is $0.10 and $0.50, so the bottom of the ladder is forty times
further per dollar than the top.

What makes it expensive is long chats, because the whole conversation is re-read on every message. Two
things help:

- Start a fresh chat when the subject changes. Use **handoff** if you need the context to come with you.
- The **tokens** page shows what you are spending and which sessions cost the most.

---

Something here is wrong, missing or unclear: **hassanriazch@gmail.com**.

# How to install Sovaurex on Linux

One file, one command. The installer puts Sovaurex in your own home folder, adds it to your app menu, and
fetches the few system packages it needs. Nothing goes outside your home folder except those packages, and
removing it is four commands.

**Time: about ten minutes, most of it downloads.**

## 1. Check your machine

- Zorin OS 18 or Ubuntu 24.04, 64-bit (Intel or AMD). Other Ubuntu-based systems with Python 3.12 should
  work too, but these two are the ones it is tested on.
- About 1.5 GB of free space while it installs. Sovaurex itself is about 25 MB; Claude Code, Node.js and the
  app runtime are the rest.
- Your normal user account with the right to use `sudo`. It asks for your password once, for the system
  packages.
- An internet connection, for the AI itself.

## 2. Download it

Go to [the latest release](https://github.com/hassanriazch8-coder/aurex-app/releases/latest) and download the
file that ends `-linux.run`, for example `Sovaurex-0.10.0-linux.run`. The number is the version, so it changes.

To check the file is the one we built, compare its fingerprint with the one on the release page:

```
sha256sum Sovaurex-*-linux.run
```

## 3. Run the installer

Open a terminal in the folder you saved it to (in Files, right click the empty space, **Open in Terminal**)
and run:

```
bash Sovaurex-*-linux.run
```

It goes through five steps and says what each one does:

1. **System packages.** Python's GTK and WebKit parts, `xdotool` and `curl`. If they are already there it
   says so and skips the password.
2. **Node.js and Claude Code.** Node.js 24 if you have nothing newer than 20, then Claude Code into your own
   home folder (not system wide).
3. **The Sovaurex files** into `~/.local/share/aurex`.
4. **The app runtime**, a private Python environment in `~/.venvs/aurex-ui`.
5. **The menu entry**, so Sovaurex shows up in your app menu like any other app.

It ends with "The Sovaurex app is installed".

## 4. Open it

Open **Sovaurex** from your app menu, or type `aurex-ui` in a terminal. It opens on its Setup page and walks you
through the rest:

- Your name and email, so your copy knows whose it is.
- The one folder Sovaurex may read and write in. Everything outside it is off limits.
- Your own Anthropic credentials: an API key, or your Claude plan by signing in to Claude Code. Anthropic
  bills you directly for the AI.
- Which parts to switch on, and a short lesson on each.

Press **Check everything** at the bottom when you are done. It tests each part and tells you in plain words
what is not working and why.

## 5. The summon bar needs Xorg

The summon bar, which reads the window in front of you, needs the Xorg desktop session.
Ubuntu and Zorin start on Wayland, which does not let any app read other windows.

To switch: log out, click your name, then the gear icon at the bottom right, pick **Zorin Desktop on Xorg**
(on Ubuntu: **Ubuntu on Xorg**) and log in. You only do this once; it remembers.

Chat, your files and the terminal work on Wayland too.

The Eyes watcher, Flow, voice and Ears run as background services on Linux and are not in this installer
yet.

## 6. Shortcuts

Sovaurex sets these up in your desktop's own keyboard settings the first time it opens:

| Shortcut | What it does |
| --- | --- |
| Ctrl+Alt+O | Open the Sovaurex window |
| Ctrl+Alt+Space | The summon bar: ask Sovaurex about what is on your screen |

Change any of them in Sovaurex: **Settings**, **Shortcuts**, click the key, press the new one. If your desktop
already uses that key for something else, Sovaurex says so and keeps the old one.

## 7. Free, and the licence key

Without a key Sovaurex runs free: chat and your files, thirty answers a week. When the week's answers are used
up, a box tells you so and how to get a key. The first card on the Setup page shows a code like
`AX-4GQ7-K2M9`; send that code when you ask for a key. It names your computer and nothing else. Paste the key
you get back into the same card.

## 8. Update to a new version

Download the new `-linux.run` and run it the same way. It replaces the app files and keeps your settings,
chats and keys.

## 9. Remove it

```
rm -rf ~/.local/share/aurex ~/.venvs/aurex-ui
rm -f ~/.local/bin/aurex-ui ~/.local/share/applications/aurex-app.desktop
rm -f ~/.local/share/icons/hicolor/scalable/apps/aurex.svg
rm -rf ~/.config/aurex-ui
```

The last line removes your Sovaurex settings and chats too; leave it out if you might come back. Claude Code
stays in `~/.npm-global`; remove it with `npm uninstall -g --prefix ~/.npm-global @anthropic-ai/claude-code`
if you do not use it on its own.

## If something goes wrong

- **"Sovaurex needs Python 3.12"**: you are on an older or newer system than Zorin OS 18 or Ubuntu 24.04.
- **"already holds a full Sovaurex"**: there is a hand-made Sovaurex in `~/.local/share/aurex`. The installer stops
  rather than overwrite it.
- **The window does not open**: run `aurex-ui` in a terminal and read what it prints. That text, and
  what **Check everything** on the Setup page says, is what to send when you ask for help.

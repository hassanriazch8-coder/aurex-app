# Sovaurex privacy policy

Last updated 29 December 2026.

The short version: Sovaurex runs on your computer. Nothing it does goes to us.

## What we collect

Nothing. Sovaurex has no accounts, no analytics, no telemetry, no crash reporting and no phone-home check. It
does not send us your files, your chats, your usage, your licence state or your machine details. There is no
server of ours for it to talk to.

## What stays on your computer

- Your files and your work folder. Sovaurex reads and writes only inside the one folder you pick on its Setup
  page.
- Your chats with Sovaurex, its activity log, its task list and its settings, in `~/.config/aurex-ui` and in
  your work folder.
- Your own credentials. If you enter an Anthropic API key it is saved in
  `~/.config/aurex-ui/credentials.json`, readable only by you. It is never shown again, never logged and
  never sent anywhere except to Anthropic as your own credential. If you sign in to your Claude plan
  instead, Sovaurex only checks that a sign-in exists; it never sees your account details.
- Anything the optional parts record: screen text while Eyes is on, audio while Ears or a meeting recording
  is running, clipboard history while that is on. All of it local, all of it off until you switch it on, and
  each one can be switched off again on its page.

## What leaves your computer, and where it goes

**To Anthropic.** To answer you, Sovaurex sends Anthropic the text of what you asked, along with whatever
Sovaurex read in order to answer: the parts of files it opened, the output of commands it ran, and, if Eyes is
on and you asked about your screen, a picture or the text of your screen. That is a normal AI request, made
with your own credentials, and Anthropic bills you for it. It is covered by Anthropic's own terms and
privacy policy, not ours.

**To services you sign in to.** If you connect an account on the Logins page, such as Gmail, ClickUp or a
Meta page, Sovaurex talks to that service as you, with the access you gave it. Those services get what you ask
Sovaurex to send them, and nothing more.

**To Anthropic's download service, once.** When you press Install Claude Code on the Setup page, Sovaurex
downloads Claude Code from Anthropic. That is an ordinary download of a public file. Sovaurex does not send
your key, your name or anything about you with it.

**To three download sites, if you ask for speech.** Flow (hold a key and talk) and Ears (read a voice note)
need a speech program and its model files on your machine. On Windows, pressing Install speech downloads
them from GitHub and Hugging Face, and pressing Install ffmpeg downloads ffmpeg from gyan.dev. Ordinary
downloads of public files, each checked against its publisher's checksum. Nothing about you goes with them.

**To GitHub, at most once a day, to look for updates.** The copy you download from the Sovaurex release page
asks GitHub's public release page whether a newer Sovaurex is out, at most once a day while it runs. It is one
plain request with nothing about you in it: no key, no name, no machine code. You can switch it off on
Settings, Updates. If you press Update, the new installer comes from the same page and is checked against the
release signature before it runs. The Microsoft Store copy never asks: the Store updates it.

**What you say never leaves your machine.** Flow and Ears listen on your own computer. The recording goes to
a temporary file next to the model, the program on your machine reads it, and Sovaurex deletes the file. No
audio is uploaded anywhere, by Sovaurex or by anybody else, and nothing about it is kept except the text you
asked for.

**One file Sovaurex may read from the Sovaurex website, and does not read in this version.** Sovaurex can download a
small signed file that says which parts of the app your licence opens. In the copy you have it is switched
off and there is no address in it to ask, so this version reads nothing from us at all. If a later version
turns it on, that is the whole of it: a plain download of one public file that is the same for everybody, at
most four times a day, and only while Sovaurex is running. Sovaurex sends nothing with the request: not your
licence key, not your name, not your machine code, not a count of anything. The website learns no more about
you than any website learns from someone downloading a file. If the download fails, or you have no internet,
Sovaurex keeps the last answer it saw and carries on, so this can never leave you locked out of your own app.

**Nowhere else.** Sovaurex forces off every optional connection in the Claude Code binary it drives:
`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`, `CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY=1` and
`CLAUDE_CODE_DISABLE_ARTIFACT=1`. So there is no telemetry, no feedback survey and nothing published to
claude.ai.

**The local model runner.** Sovaurex runs its small local models (the reply voice, the wake word check and
picture search) with Microsoft's onnxruntime, and switches its telemetry off in code before a model loads
(`ORT_DISABLE_TELEMETRY=1` and `disable_telemetry_events()`). On Windows, onnxruntime may log one start-up
event to Windows' own event tracing in the moment before that setting applies. It says onnxruntime started
and holds nothing of yours: no files, no audio, no text. Windows records it only when a trace session is
collecting, and whether it ever reaches Microsoft is decided by your Windows diagnostic data settings, not
by Sovaurex.

## Your licence key

Your key holds the name it was cut for, your tier, its end date, a code for the computer it belongs to, and
a short random id. It is checked on your computer, offline. Your key is never uploaded and never sent
anywhere. The random id lets
the owner tell which key a leaked copy came from. We keep our own list of the keys we cut, which holds the
name or company a key was for and nothing else about you.

## Children

Sovaurex is not for anyone under 18.

## Deleting everything

On Linux, delete `~/.config/aurex-ui`, `~/.local/share/aurex`, `~/.local/state/aurex`, `~/.venvs/aurex-ui`
and your work folder. On Windows, uninstall Sovaurex, then delete `.config\aurex-ui`, `.local\share\aurex` and
`.local\state\aurex` in your user folder, `%LOCALAPPDATA%\Aurex`, `%LOCALAPPDATA%\aurex-ui` and your work
folder. The Microsoft Store copy keeps those `%LOCALAPPDATA%` files in `.local\share\aurex\local` in your
user folder instead. That is all of it. There is nothing of yours anywhere else to delete.

## Changes

If this policy changes, the new version ships with the next Sovaurex update, with a new date at the top.

## How your data is protected, in plain words

**Leaving your computer: encrypted, always.** Every connection Sovaurex makes is HTTPS, which is TLS. That
covers the questions it sends Anthropic with your credentials and every optional service you switch on. There
is no plain-text connection anywhere in Sovaurex. This version fetches nothing at all from the people who sold
it to you, and the most a later one could is the single public settings file described above, which carries
nothing about you in either direction.

**On your computer: not encrypted, and you should know that.** Your chats, your activity log, your settings
and your work folder are ordinary files in your home folder. Sovaurex does not encrypt them. The files that hold
credentials are written so that only your user account can read them, and your licence key the same, but that
is file permissions and your computer's login, not encryption. Anyone who can already read your home folder,
or who takes the disk out, can read them.

If that matters to you, turn on your operating system's full-disk encryption. On Ubuntu and Zorin that is
LUKS, offered when you install. It is the right tool for this and it protects everything at once, not just
Sovaurex. We would rather tell you to do that than pretend a lock inside the app does more than it does.

**Your phone, if you pair one.** The link runs over Tailscale, which is encrypted end to end between your own
devices. Pairing uses a 6-digit code that lasts 10 minutes and allows 5 tries. Your phone's key is kept on the
computer only as a one-way hash, so the stored copy cannot be turned back into the key.

**Your licence key** is signed, not encrypted. The signature is what proves it is real and unedited; the key
holds no secret of yours and nothing worth hiding.

## Contact

Privacy questions go to Hassan Riaz, the owner of Sovaurex, at hassanriazch@gmail.com.

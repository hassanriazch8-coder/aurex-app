# How to install Sovaurex on Windows

Two ways: the installer, or the single file. The installer shows you the privacy notice and the licence,
asks which permissions you are giving, and puts Sovaurex in your own user folder. Nothing goes into Program
Files, and Uninstall takes it all out again. The single `Aurex.exe` is the same program with none of that:
download, run, delete when you are done. Either way Sovaurex adds one entry to your sign-in, so it is already
running in the tray when you start the PC. Turn that off in Task Manager, **Startup apps**, if you would
rather open it yourself.

**Time: about ten minutes, most of it downloads.**

## 1. Check your machine

- Windows 10 or Windows 11, 64-bit.
- About 2 GB of free space while you set it up. The program is 100 MB, but Claude Code lands twice while it
  installs, so Sovaurex asks for 1.5 GB free before it will fetch it. Once it is in, Sovaurex and Claude Code
  together sit at roughly 450 MB, plus 350 MB if you add the speech files for Flow and Ears.
- An internet connection, for the AI itself.

## 2. Download it

Go to [the latest release](https://github.com/hassanriazch8-coder/aurex-app/releases/latest) and download
either:

- The file that starts `Sovaurex-Setup`, the installer. Run it, read the two notices, tick the permissions you
  are happy with, and it installs for your user only. No administrator password. The number on the end is
  the version, so it changes.
- `Aurex.exe`, the single file. Put it anywhere you like. Your Desktop is fine, so is a folder of its own.

About 100 MB of space for either. Claude Code is another 320 MB, fetched on first run, and the speech files
for Flow and Ears are 350 MB more, fetched only if you ask for them.

## 3. Windows will warn you. This is expected

The first time you run it, Windows SmartScreen shows a blue box saying **"Windows protected your PC"**.

That is not a virus warning. It is Windows saying it has not seen this program often enough yet. Code
signing certificates cost a few hundred dollars a year and Sovaurex does not have one.

To run it anyway: click **More info**, then **Run anyway**.

If you would rather check first, that is reasonable. Upload the file to
[VirusTotal](https://www.virustotal.com/) and see for yourself.

## 4. First run

Double-click `Aurex.exe`. The window takes a few seconds the first time, because it unpacks itself, and is
quick after that. It opens on its **Setup** page.

Work down that page:

1. **Your machine code.** The first card shows a code like `AX-4GQ7-K2M9`. You only need it to buy a plan.
   Without a key, Sovaurex runs free: chat and your files, thirty answers a week. When those are used up, or
   when a subscription key's month ends, Sovaurex stops and asks for a key: send it the machine code and paste
   the key you get back into the box it shows.
2. **Your work folder.** Pick the one folder Sovaurex is allowed to read and write. It cannot touch anything
   outside it. Choose a real project folder, not your whole drive.
3. **Claude Code.** Press **Install Claude Code**. Sovaurex thinks by driving Claude Code and cannot do
   anything without it, so this is not optional. It downloads about 320 MB from Anthropic and the button
   counts as it goes. The app will not ship Claude Code itself: Anthropic's terms do not allow passing it on.
4. **Your AI access.** Either paste an Anthropic API key, or sign in to the Claude plan you already pay for.
   See the next section if you have neither.
5. **Switches.** Turn on the parts you want. Everything is off until you say otherwise.
6. **The six lessons.** Short, worth reading. They cover how to stop it, what it can reach, and what it
   never touches.
7. **Check everything.** The last button runs the app's own self-test and tells you what is not set up yet.

### Flow and Ears (talking instead of typing)

Flow lets you hold **Right Ctrl**, talk, and have your words land in whatever box the cursor is in. Ears
reads a voice note or any audio file. Both listen on your own machine and send nothing anywhere.

They need Whisper on your PC, which is a one-time 350 MB download:

1. Setup page, **Install speech**. The button counts as it downloads.
2. For voice notes that are not wav, mp3, flac or ogg (a WhatsApp note is Opus), also press
   **Install ffmpeg**. That is 119 MB and only Ears needs it.
3. Automations page, turn **Flow** on. Off closes the microphone again. Flow is part of Sovaurex, so it
   keeps working with the window closed, and comes back with Sovaurex when you sign in until you turn it off.
4. Open Notepad, hold Right Ctrl, say a sentence, let go.

Urdu and mixed speech come out as English in Flow. Ears keeps a note in the language it was said in.
Meetings record your microphone and what the computer plays, and are not yet confirmed on a real PC.

### Closing and opening Sovaurex

Closing the window does not stop Sovaurex. It hides the window and keeps Eyes, Flow, meetings and the phone
link running, the way a messaging app does. The Sovaurex icon by the clock shows it is still on.

- **Ctrl+Alt+O**, or a click on the tray icon, opens the window again.
- Right-click the tray icon and pick **Quit Sovaurex** to stop all of it.
- **Ctrl+Alt+Space** from any app brings up the summon bar: a small Sovaurex over the app you are in, with that
  window attached so you can ask about it or tell Sovaurex what to do. **Esc** closes it, the **x** leaves the
  window out, and **Open in Sovaurex** carries the chat on in the main window. Windows on Eyes' private list
  are never attached.
- Every shortcut can be changed on **Settings, Shortcuts**: press Change, then the keys you want.
- Sovaurex's notifications show in the corner of the screen and stay in the notification centre: a reply
  that finished while you were in another app, a question waiting for your OK, what Flow heard, and Hands
  starting or stopping. If you see none, check that Windows notifications are on and Focus is off.
Sovaurex's own speaking voice and listening to what Chrome plays are Linux only for now, and the app says so
rather than half-working.

## 5. Getting an Anthropic key

If you already pay for Claude, sign in on the Setup page instead and skip this.

1. Go to [console.anthropic.com](https://console.anthropic.com/) and make an account. This is Anthropic's
   developer console, which is a separate thing from a claude.ai subscription.
2. Add a small amount of credit. Five dollars goes a long way.
3. Create an API key and copy it.
4. Paste it into the Setup page.

Anthropic bills you directly for what you use. Sovaurex takes no cut and adds no markup. A normal working day
is cents.

Keep that key private. Sovaurex stores it on your machine and sends it to nobody but Anthropic.

## 6. Putting in a licence key

If you bought a plan, you will have one long line of text.

1. Open the Setup page.
2. Paste the line into the licence card.
3. Press **Use this key**.

The key is tied to the one computer whose code you sent, and it is checked on your machine with no server
involved. If you move to a new computer, send the new machine code and ask for a replacement.

## If something goes wrong

**The window opens and closes again.**
Run it from a terminal so you can see what it says. Open PowerShell in the folder and run:

```
.\Aurex.exe
```

It also writes a log of its own startup every time it runs. Find it at:

```
%LOCALAPPDATA%\Aurex\aurex-startup.log
```

Send that file to **hassanriazch@gmail.com** and it will say exactly where it stopped.

**The window is blank.**
Sovaurex uses Microsoft Edge WebView2 to draw its pages. It is part of Windows 10 and 11 already, but on a
machine where it has been removed, install the
[WebView2 runtime](https://developer.microsoft.com/microsoft-edge/webview2/) and try again.

**It says the key is for a different computer.**
A key names one machine. Send your machine code from the Setup page and ask for a replacement.

**It will not touch my files.**
Check the work folder on the Setup page. Sovaurex can only read and write inside that one folder.

## Uninstalling

If you used the installer: Settings, Apps, find **Sovaurex**, Uninstall. Or run `unins000.exe` from the folder
it installed into. That takes out the program, the Start menu entry, the shortcuts and the sign-in entry.

If you used the single file: right-click the tray icon, **Quit Sovaurex**, then delete `Aurex.exe`. That is the
program gone. Turn its line off in Task Manager, **Startup apps**, too, or Windows keeps looking for it at
sign-in.

Either way, the settings and notes are kept, in case you come back. To remove those as well, delete these
folders:

```
%LOCALAPPDATA%\Aurex
%USERPROFILE%\.config\aurex-ui
%USERPROFILE%\.config\aurex-eyes
%USERPROFILE%\.local\share\aurex
```

Claude Code is a separate program that Sovaurex only fetched for you. It stays in `%USERPROFILE%\.claude` and
uninstalling Sovaurex leaves it alone. Delete that folder too if you want the 320 MB back and nothing else on
the machine uses it.

Your own work stays where it is. Sovaurex never puts anything in your work folder except what you asked it to.

---

Stuck on something this page does not cover: **hassanriazch@gmail.com**.

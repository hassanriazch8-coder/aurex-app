# How to install Aurex on Windows

Aurex is one file. There is no installer, nothing is written into Program Files, and nothing is added to
your startup. You can delete the file and it is gone.

**Time: about five minutes, most of it getting an API key.**

## 1. Check your machine

- Windows 10 or Windows 11, 64-bit.
- About 100 MB of free space.
- An internet connection, for the AI itself.

## 2. Download it

Go to [the latest release](https://github.com/hassanriazch8-coder/aurex-app/releases/latest) and download
`Aurex.exe`. Put it anywhere you like. Your Desktop is fine, so is a folder of its own.

## 3. Windows will warn you. This is expected

The first time you run it, Windows SmartScreen shows a blue box saying **"Windows protected your PC"**.

That is not a virus warning. It is Windows saying it has not seen this program often enough yet. Code
signing certificates cost a few hundred dollars a year and Aurex does not have one.

To run it anyway: click **More info**, then **Run anyway**.

If you would rather check first, that is reasonable. Upload the file to
[VirusTotal](https://www.virustotal.com/) and see for yourself.

## 4. First run

Double-click `Aurex.exe`. The window takes a few seconds the first time, because it unpacks itself, and is
quick after that. It opens on its **Setup** page.

Work down that page:

1. **Your machine code.** The first card shows a code like `AX-4GQ7-K2M9`. You only need it to buy a plan.
   Without a key, Aurex runs free: chat and your files, thirty answers a week.
2. **Your work folder.** Pick the one folder Aurex is allowed to read and write. It cannot touch anything
   outside it. Choose a real project folder, not your whole drive.
3. **Your AI access.** Either paste an Anthropic API key, or sign in to the Claude plan you already pay for.
   See the next section if you have neither.
4. **Switches.** Turn on the parts you want. Everything is off until you say otherwise.
5. **The six lessons.** Short, worth reading. They cover how to stop it, what it can reach, and what it
   never touches.
6. **Check everything.** The last button runs the app's own self-test and tells you what is not set up yet.

## 5. Getting an Anthropic key

If you already pay for Claude, sign in on the Setup page instead and skip this.

1. Go to [console.anthropic.com](https://console.anthropic.com/) and make an account. This is Anthropic's
   developer console, which is a separate thing from a claude.ai subscription.
2. Add a small amount of credit. Five dollars goes a long way.
3. Create an API key and copy it.
4. Paste it into the Setup page.

Anthropic bills you directly for what you use. Aurex takes no cut and adds no markup. A normal working day
is cents.

Keep that key private. Aurex stores it on your machine and sends it to nobody but Anthropic.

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
Aurex uses Microsoft Edge WebView2 to draw its pages. It is part of Windows 10 and 11 already, but on a
machine where it has been removed, install the
[WebView2 runtime](https://developer.microsoft.com/microsoft-edge/webview2/) and try again.

**It says the key is for a different computer.**
A key names one machine. Send your machine code from the Setup page and ask for a replacement.

**It will not touch my files.**
Check the work folder on the Setup page. Aurex can only read and write inside that one folder.

## Uninstalling

Delete `Aurex.exe`. That is the program gone.

To remove its settings and notes as well, delete these folders:

```
%LOCALAPPDATA%\Aurex
%USERPROFILE%\.config\aurex-ui
%USERPROFILE%\.config\aurex-eyes
%USERPROFILE%\.local\share\aurex
```

Your own work stays where it is. Aurex never puts anything in your work folder except what you asked it to.

---

Stuck on something this page does not cover: **hassanriazch@gmail.com**.

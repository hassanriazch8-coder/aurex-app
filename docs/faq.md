# Sovaurex FAQ

## Cost and licensing

**How much is it?**
A subscription, monthly or yearly. Free $0, Starter $19, Pro $59, Agency $149 a month. A year costs ten
months, so $190, $590 and $1,490. Stop whenever you like. The free tier needs no card and no account and
stays free, with thirty answers a week.

**Do I pay for the AI separately?**
Yes, and directly to Anthropic, not to Sovaurex. You use your own Anthropic API key or your own Claude plan.
Sovaurex takes no cut and adds no markup, and bills you at Anthropic's own prices.

**Is there a free version?**
Yes. With no licence key at all, Sovaurex runs as Free: chat and your files, thirty answers a week, reset every Monday. No
card, no sign-up. You still need your own Anthropic key or Claude plan, the same as every other plan. It is enough to see what the app is and too capped to run a business on.

**How do I buy it?**
Email **hassanriazch@gmail.com** with the plan you want and the machine code from your Setup page. Card
checkout is being set up and the main page will carry the link when it is live.

**Can I use one key on two computers?**
A key names one computer. Pro covers two and Agency covers five, which means two or five keys. Ask and you
get the extra keys for the same purchase.

**I am getting a new laptop.**
Send the new machine code and ask for a replacement key.

**Does it phone home to check my licence?**
No. The key is signed and is checked on your own machine. There is no licence server, so Sovaurex works with no
internet except for the AI itself.

## Privacy and security

**What leaves my computer?**
The text of your question, to Anthropic, under your own key. That is all. No telemetry, no crash reports, no
analytics, no account.

**Are my files uploaded?**
No. Sovaurex reads and writes them on your machine. The contents of a file go to Anthropic only when that is
what you asked about, the same as pasting it into Claude yourself.

**Is my screen uploaded?**
No. Eyes reads your screen locally. Pictures are held in memory, not written to disk.

**What does Eyes write down?**
Which app and window was in front, where you clicked and the word under the click, and that you typed, as a
count only, never which keys. It blanks out card numbers, ID numbers, one-time codes, passwords and API keys
first. It is stored in a local database that is never backed up and is deleted after seven days.

**Can it see my bank or my password manager?**
No. Eyes refuses to look at password managers, banking and payment windows, private browsing, and sign-in
and password prompts. Nothing from those windows is read or stored.

**Can it click things in those apps?**
Hands permissions are per app and start at Never. Nothing can be driven until you set that app yourself.

**Where is my API key kept?**
On your machine, in your own user folder, and it is sent to nobody but Anthropic.

**Is it open source?**
No. Sovaurex is a paid product. This repository holds the release and the documentation. The open-source
components inside it keep their own licences and their full texts ship with the app.

## Running it

**Windows says it protected my PC.**
That is SmartScreen saying it has not seen this program often enough yet, not a virus warning. Click More
info, then Run anyway. Sovaurex has no code signing certificate; they cost a few hundred dollars a year.
Check the file on VirusTotal if you would rather be sure.

**Does it need admin rights?**
No. It is one file you run as yourself.

**Does it install anything or change my system?**
Very little. Nothing in Program Files and no services. It adds one entry to your sign-in, so it runs in the
tray from the moment you sign in; turn that off in Task Manager, Startup apps. Quit it from the tray icon,
delete the exe, and the program is gone.

**Will it slow my machine down?**
Eyes is the only part that works continuously, and it looks a few times a second at most and reads a window's
text at most once every eight seconds. If you would rather it did not, turn it off.

**What does it need installed?**
On Windows, nothing. Microsoft Edge WebView2, which draws its pages, is already part of Windows 10 and 11.

**Does it work offline?**
The app, your files and the licence check work with no internet. The thinking does not, because that is
Anthropic answering.

**Which languages?**
English and Urdu, in chat and in voice.

## What it can and cannot do

**Can it use websites I am signed in to?**
Yes, through Hands, by driving your own browser the way you would. It does not store or ask for your
passwords.

**Will it post or send things on my behalf?**
Only what you asked for in that conversation. It never types on LinkedIn, and it never presses the final
send on a proposal or an application: it fills the form and you press the button.

**Can I stop it mid-way?**
Move the mouse. It stops and will not resume until you say so.

**Can it run while I am away from the machine?**
Yes, with Automations, and the Lid closed setting keeps it going when you shut the laptop.

**Is everything working on Windows?**
Not yet. Chat, files, the editor, memory, Hands and Eyes are tested on Windows. Flow, the built-in
terminal, Automations, backups, the phone link, meetings, Ears and the built-in browser are in the Windows
build and not yet confirmed on a real PC. The
[platform table](../README.md#platform-support) is kept honest and updated as each one lands.

**What is it built on?**
Claude Code, by Anthropic.

## Getting help

Email **hassanriazch@gmail.com**. If the app would not start, attach the startup log, which is at
`%LOCALAPPDATA%\Aurex\aurex-startup.log` on Windows. It says exactly where it stopped.

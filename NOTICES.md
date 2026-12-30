# Third-party notices

Sovaurex stands on open-source work. This lists what it uses, under which licence, and how it is used. Nothing
here is owned by Sovaurex.

## Shipped inside Sovaurex

| Component | Version | Licence | Used for |
|---|---|---|---|
| Monaco Editor | 0.58.0 | MIT (Microsoft) | The code editor in the Files and Code panes |
| xterm.js and addon-fit | 6.0.0 / 0.11.0 | MIT (The xterm.js authors) | The terminal pane |
| Geist and Geist Mono | latest | SIL Open Font License 1.1 (Vercel) | The app's type |

## Installed by the Sovaurex installer, on your machine, from their own publishers

| Component | Licence | Used for |
|---|---|---|
| Claude Code (`@anthropic-ai/claude-code`) | Anthropic's own terms | Drives the AI. Shipped unmodified, with every sign-in method it comes with left working |
| `claude-agent-sdk` (Python) | MIT (Anthropic) | How Sovaurex talks to Claude Code |
| Node.js | MIT | Runs Claude Code |
| Python 3.12 | Python Software Foundation License | Runs Sovaurex |
| PyGObject, GTK 3, GDK, GLib, Pango, Cairo | LGPL 2.1 or later | The window and its widgets |
| WebKitGTK (`gir1.2-webkit2-4.1`) | LGPL 2.1 / BSD 2-clause | Draws Sovaurex's screens |
| `python-xlib` | LGPL 2.1 or later | Reads window and screen state on Linux |
| `onnxruntime` | MIT (Microsoft) | Runs the small local models |
| `xdotool` | BSD 3-clause | Mouse and keyboard control for Hands |

The LGPL parts are used as shared libraries that your own system provides, through the normal dynamic
linking they are designed for. None of them is statically bundled into Sovaurex, none is modified, and you are
free to replace any of them with your own build. Their source is available from your distribution and from
each project. Ask whoever gave you Sovaurex if you want a pointer to a specific one.

MIT and the Open Font License require the copyright notice and the permission notice to travel with the
software. The three components shipped inside Sovaurex carry their full licence text in `legal/third-party/`,
beside this file:

| File | Covers |
|---|---|
| `monaco-editor-LICENSE.txt` | Monaco Editor |
| `xterm-LICENSE.txt`, `xterm-addon-fit-LICENSE.txt` | xterm.js and its fit addon |
| `geist-font-LICENSE.txt` | Geist and Geist Mono |

The parts your own machine installs keep their licences where their publisher put them. Their projects:

- Monaco Editor: github.com/microsoft/monaco-editor
- xterm.js: github.com/xtermjs/xterm.js
- Geist: github.com/vercel/geist-font
- claude-agent-sdk: github.com/anthropics/claude-agent-sdk-python
- onnxruntime: github.com/microsoft/onnxruntime
- python-xlib: github.com/python-xlib/python-xlib
- xdotool: github.com/jordansissel/xdotool
- GTK, GLib, Pango, Cairo, WebKitGTK, PyGObject: gnome.org and webkit.org

Stock photos, music and any other media Sovaurex fetches for you come from the service you fetched them from,
under that service's own licence. Sovaurex does not grant you rights to anything it downloads.

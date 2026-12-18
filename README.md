# Passgen

A secure password generator with a Tkinter GUI and a command-line interface, written in Python.

## Features
- Length 4-64, with uppercase, lowercase, digits and symbols options
- Option to exclude look-alike characters (O, 0, l, 1, I)
- Uses Python's `secrets` module (cryptographically secure randomness)
- Guarantees at least one character from every selected type
- Entropy-based strength meter
- One-click copy to clipboard
- CLI for scripting

## Project structure
```
passgen/
├── src/passgen/
│   ├── core.py        # password logic (no GUI)
│   ├── gui.py         # Tkinter interface
│   ├── cli.py         # command-line interface
│   └── __main__.py    # python -m passgen
├── web/               # Flask web version (deploy on Vercel)
├── tests/test_core.py # pytest suite
├── scripts/launcher.py# PyInstaller entry point
├── .github/workflows/build.yml  # CI: tests + executables
└── pyproject.toml
```

## Install and run
Requires Python 3.9+ (Tkinter is included with the standard Windows/macOS installers;
on Debian/Ubuntu run `sudo apt install python3-tk`).

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"

passgen                       # launch the GUI  (or: python -m passgen)
passgen-cli -l 24 -n 5        # five 24-character passwords
passgen-cli --no-symbols --no-ambiguous
```

## Run the tests
```bash
pytest
```

## Build a standalone executable
Creates a single file you can share with people who don't have Python installed:

```bash
pip install -e ".[dev]"
pyinstaller --onefile --windowed --name PasswordGenerator --paths src scripts/launcher.py
```
The result is in `dist/` (`PasswordGenerator.exe` on Windows). Build on each OS you
want to support; PyInstaller does not cross-compile. The included GitHub Actions
workflow builds all three automatically.

## Build a pip package
```bash
python -m build        # creates dist/*.whl and dist/*.tar.gz
```

## Release with GitHub
1. Push the repo to GitHub.
2. Tests run on every push; executables are built as downloadable workflow artifacts.
3. Tag a version (`git tag v1.0.0 && git push --tags`) to trigger a release build.

## Web version (deploy to Vercel)
The `web/` folder is a self-contained Flask app that anyone can use in a browser.

Run it locally:
```bash
cd web
pip install -r requirements.txt
flask --app app run        # open http://127.0.0.1:5000
```

Deploy for free on Vercel:
1. Push this repo to GitHub.
2. On vercel.com choose **Add New > Project** and import the repo.
3. Set **Root Directory** to `web`, leave everything else as default, and click **Deploy**.
4. You get a public link like `https://your-project.vercel.app` (add your own domain later under Settings > Domains).

### Web interface
The web page uses the "PassGen Soft Light & Dark" design (Tailwind via CDN, Inter / JetBrains Mono fonts):
- Light and dark theme (follows the system, toggle in the header, choice is remembered)
- Three modes: **Random** password, memorable **Passphrase**, and **PIN**
- Quick presets (High Security, Memorable, PIN, Dev Token, Wi-Fi Key)
- Live strength meter with entropy, pool size and estimated crack time
- Colour-coded characters, show/hide, one-click copy
- Bulk generator (1-20 passwords) with Copy All and `.txt` export
- Session history that lives in memory only and is wiped on log out

All generation happens in the browser with `crypto.getRandomValues()`. The Flask `/api/generate`
endpoint still exists (and is tested) but the page no longer needs it.

### Web accounts and saved passwords
The web version has a sign-up page, a login page and a password vault:
- Create an account with a username and a master password.
- Generate a password, enter the account name (Gmail, Instagram, ...) and the username/email, then **Save**.
- Saved entries (account, username, password) are encrypted in the browser (AES-256-GCM, key derived from the master password with PBKDF2, 600,000 iterations) and stored only in that browser's local storage. Nothing is sent to the server.
- Show, copy or delete entries, and download a plain-text `.json` backup.
- Limits: data stays in one browser on one device, clearing site data erases it, and there is no master-password recovery. Needs HTTPS or localhost.

`web/core.py` is a copy of `src/passgen/core.py`. If you change the logic, copy it over again.

## License
MIT

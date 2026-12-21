# desktop-update-lab

Compare installed and offered desktop versions offline.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m compileall -q app.py
xvfb-run -a python test_window.py
```

## Example

Enter `1.2.0 1.10.0` to see an available update. Reversing the inputs reports an older offer. Run `python app.py` on Linux with Python 3.12 and Tk. Choose Save, reopen the app, then export to a fresh JSON file. The last saved input lives in `~/.desktop-update-lab.json`. CI uses a virtual display on Ubuntu with Xvfb and xauth.

## Limitations

Three numeric components only. No package fetching or installation. State is plain text. Use synthetic data. Single window and single process only.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

from pathlib import Path
import tempfile
import json
import app


with tempfile.TemporaryDirectory() as folder:
    state = Path(folder) / "state.json"
    target = Path(folder) / "output.json"
    root, entry, save, export = app.window(state)
    root.update()
    entry.insert(0, "1.2.0 1.10.0")
    assert save() == "available"
    root.destroy()
    root, entry, save, export = app.window(state)
    root.update()
    assert entry.get() == "1.2.0 1.10.0"
    export(target)
    assert json.loads(target.read_text()) == "available"
    try:
        export(target)
    except FileExistsError:
        pass
    else:
        raise AssertionError("existing export replaced")
    assert app.transform("1.0.0 1.0.0") == "current"
    assert app.transform("2.0.0 1.9.9") == "older offer"
    assert app.transform("1 2") == "invalid version"
    root.destroy()

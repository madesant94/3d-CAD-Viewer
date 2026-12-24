# CAD Desk

A local inspection desk for self-contained interactive HTML models and their source files. No server or sign-in.

## Open on a Mac

1. Download the repository ZIP and unzip it. Open index.html in Chrome.
2. Click **Open files** and select your exported HTML and Python script together. You can also drop them on the sidebar.
3. Switch between files in the sidebar. **Source** shows the HTML, **Preview** reloads it and **Expand** fills the screen. Press Esc to return.

For Plotly exports from render.py, drag to rotate, scroll to zoom and click legend entries to hide modules. Use the camera icon to export a PNG. Inside, Front, Closed and Electronics are presets tuned for the ZOD assembly. Other STEP assemblies may have different axes or part names.

Only open trusted HTML. The preview allows embedded JavaScript and downloads in a sandbox and restricts external resources. Files with external assets may fail to load. Python and JS source files are read-only and never executed by the desk. Refreshing clears the file list. Switching files resets the view.

## Optional STEP conversion

Use Python 3.12. In Terminal, change into the unzipped folder and run once.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install cadquery==2.7.0 plotly==7.3.0
```

Run this for each conversion, substituting your file path. You can drag the file from Finder into Terminal after typing the command and a space.

```sh
.venv/bin/python render.py "/path/to/model.step"
```

Open model-Viewer.html beside the STEP file. Repeating the command replaces that generated file. Append additional aligned STEP paths to display them together. The first file determines the output name. The browser alone cannot convert STEP. This is a visual mesh preview. Use the CAD solids for measurements and interference tests.

Keep private input files and generated exports outside the repo or in the ignored local/ folder.

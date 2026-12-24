# CAD Desk · STEP inspection

Open **index.html** in Chrome or Edge with WebGL enabled. No account, local server or manual conversion is needed. The repository version downloads pinned JavaScript and WebAssembly dependencies from jsDelivr. The app reads CAD files in the browser and has no upload backend. For disconnected or sensitive work use the offline build.

## Inspect a model

1. Drop one or more .step or .stp files onto the page, or click **Add STEP**. Files retain their original coordinates. They must already be aligned for overlays.
2. Drag to orbit, right-drag to pan, scroll to zoom. **Fit** frames visible solids. The front view looks along +X with -Y up, tailored to ZOD. **Inside** hides parts named Rear, Rear cover or Rear housing, then looks into the assembly. **Show all** restores visibility.
3. Expand a module and toggle a checkbox to hide it. Click a solid or its name to select it. **Isolate** keeps only the selected solids visible. **Reset** clears selection.
4. Pick two solids for their closest mesh surface distance in mm. Results are approximate. A zero gap can mean contact or intersection. A fully enclosed solid can have a positive surface gap even though volumes overlap. Use a solid CAD kernel for tolerance decisions.
5. Pick X, Y or Z to clip the scene. Slide the plane and use **Flip** to see the other side. Cuts are uncapped. Measurements still use the entire mesh. **PNG** saves the viewport.

Large imports can temporarily block the tab. Remove an overlay with its own Remove button. Reloading clears the session. This viewer does not edit STEP files, solve mates or retain a design tree. File grouping and colours depend on the exporter.

## Offline build

With Node.js and npm installed, run these commands in the project folder.

```sh
npm install
npm run build
```

Open offline/index.html. The whole offline folder can be copied to another machine. The build embeds Three.js, three-mesh-bvh and the unmodified occt-import-js runtime and WASM binary. See the included notices and [occt-import-js source](https://github.com/kovacsv/occt-import-js). To replace the runtime install a compatible package version and rebuild.

## HTML and scripts

**HTML & scripts** opens the previous desk. Use trusted, self-contained HTML. Preview JavaScript runs in a sandbox with downloads enabled. Python source is read-only. To run a trusted CadQuery generator use a separate terminal and export its geometry to STEP, then drop the resulting file into the viewer. Browser uploads never launch Python.

The optional render.py creates a standalone Plotly HTML export. With Python 3.12 installed run

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install cadquery==2.7.0 plotly==7.3.0
.venv/bin/python render.py "/path/to/model.step"
```

This replaces model-Viewer.html alongside the input. Append additional aligned STEP paths for overlays. Private geometry belongs outside the public repository.

## Smoke check

Load ZOD-M1 and its keepouts together. Expect 232 meshes, XYZ 95 × 190 × 140 mm. Click Inside, select Front and Camera_PCB and check for approximately 0.54 mm. Try Isolate, Y section, Flip, Show all and remove the keepout file. Expect 226 meshes remaining.

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository layout

Coursework for CSE 618 — Geographic Information System Lab, University of Chittagong (Group 08).
The git root is `Lab Tasks/` and holds three independent units that share no build system:

- **`Task 01/`** — standalone Python scripts that parse ESRI shapefiles *from first principles*
  with `struct`, reading the 100-byte header and stepping record-by-record through the `.shp`
  rather than using a library. `demo_raw.py` (header fields), `display.py` (plot geometry via
  matplotlib), `gui.py` (tkinter file picker + plot). Each defines a `task_NN(filepath)` function.
- **`Task 02/`** — QGIS project and source data, not code. `Group08_Station.{shp,shx,dbf,prj,cpg}`
  is the group's own survey dataset: 20 points around the university (~22.47 N, 91.79 E).
- **`Task 02 - Web App/`** — the ShapeView browser shapefile viewer. The only real codebase here;
  everything below concerns it.

The Python side (`pyproject.toml`, `uv.lock`, geopandas + matplotlib, Python >= 3.12) is managed
with **uv** and is unrelated to the web app's npm project.

## Commands

Python tasks, from the repo root:

```bash
uv run "Task 01/demo_raw.py"     # scripts are run directly; no CLI entry point
```

Web app, from `Task 02 - Web App/`:

```bash
npm run dev -- --port 5300   # see the port note below
npm run build                # tsc --noEmit && vite build
npm run typecheck
npm run preview -- --port 5301
```

**There is no test suite, linter, or formatter anywhere in this repository.** Do not invent
`npm test`/`npm run lint` invocations. `npm run typecheck` is the only automated check; verify
behaviour by driving the app in a browser against `Task 02/Group08_Station.*`.

**Port range 5138–5237 is reserved by Windows on this machine**, which swallows Vite's default
5173 and fails with a confusing `listen EACCES` even on `127.0.0.1`. Always pass an explicit port
outside that range. Confirm the current exclusions with:
`netsh interface ipv4 show excludedportrange protocol=tcp`

**PowerShell eats npm's `--` separator**, so `npm run preview -- --port 5301` reaches Vite as
`vite preview 5301` — it reads 5301 as the *output directory* and dies with "The directory dist does
not exist". Call the binary directly instead: `npx vite preview --port 5301 --strictPort`.

## ShapeView architecture

React 19 + Vite 7 (TypeScript), Leaflet, shpjs, proj4, JSZip, html-to-image. Fully client-side —
no backend, no uploads — and `vite.config.ts` sets `base: './'` so `dist/` runs from any static
subdirectory.

Ported from a Claude Design prototype (`ShapeView.dc.html` in Claude Design project
`f3b8f9ba-fd6c-4fa9-9d8e-4d2cad4e5b61`). That prototype ran on a preview-only runtime where
`{{ }}` holes were filled from a flat `renderVals()` object and `style-hover="…"` attributes were
compiled into injected `:hover` rules. None of that ships: the template became JSX and every
pseudo-class rule became a real class in `src/styles.css`. Visual constants (colours, radii,
spacing) trace back to that design — keep them in sync when changing appearance.

### State and data flow

`App.tsx` owns **all** application state and passes it down; no context, no store. The `Layer`
object (`src/types.ts`) is the single source of truth for a loaded dataset — its parsed GeoJSON,
geometry counts, inferred field types, CRS label/EPSG, extent and symbology.

Three load entry points in `lib/loadShapefile.ts` — zip archive, loose files, bundled sample — all
converge on one private `buildLayer()`, so validation, field-type inference, extent computation,
CRS handling and palette assignment happen in exactly one place. Add new sources by routing them
there rather than constructing a `Layer` directly. Failures throw `AppError` (title + message)
from `lib/errors.ts`, which the sidebar renders as a two-line card; non-fatal problems are
returned as `warnings` instead.

Every feature is stamped with a `__fid` index at load time. That field is the join key that makes
map↔table selection work in both directions, and it is stripped again on GeoJSON export.

**Two geometry vocabularies, deliberately shown side by side.** `layer.counts` maps *GeoJSON* type
to feature count, because shpjs hands the app GeoJSON — so the UI says things like `MultiPolygon`,
which the shapefile spec does not define at all. `lib/shapeType.ts` reads byte 32 of the `.shp`
header for the file's own answer (`5 — Polygon`), and `LayerMetadata` renders both: a `Geometry`
row spelling out "*N* features" and a separate `Shape type` row. Writing the count as `(N)` next to
a type name reads as a type code and has already caused confusion — keep the wording explicit.
The zip path has to re-inflate the `.shp` entry to read those 36 bytes, since JSZip cannot inflate
part of an entry.

### Theming

Colours are declared **only** as CSS custom properties on `:root` in `src/styles.css`, with the
dark palette as a single `:root[data-theme='dark']` override block. Components reference
`var(--sv-…)` from their inline styles; adding a hex literal to a component re-breaks dark mode, so
add a token instead. Two deliberate exceptions: `GEOM_COLORS`/`PALETTE` in `constants.ts` are layer
symbology *data*, and a few `#ffffff` foregrounds sit on an accent or geometry-badge background in
both themes. Leaflet's own stylesheet hardcodes white for its controls, so the dark rules for
`.leaflet-control-zoom` / `.leaflet-control-attribution` need `!important` to win.

`hooks/useTheme.ts` owns the state: `localStorage['shapeview:theme']` if set, otherwise
`prefers-color-scheme`, with an effect stamping `data-theme` on `<html>`. The same key is read by a
small inline script in `index.html` that runs before the bundle, so a stored dark preference does
not flash light — **change one and you must change the other.**

**"Dark" means two independent things.** `DARK_BASEMAPS` in `constants.ts` and `darkBasemap` in
`exportPng.ts` describe whether the *tiles* are dark; they drive graticule contrast and the backdrop
of an exported image. Neither has anything to do with the UI theme, and `useLeafletMap` should keep
keying the graticule off the tiles it is drawn over.

`src/team.ts` holds the group label, course line and member roster (shipped as placeholders) shared
by the footer, the header badge and `AboutDialog`. Don't inline those strings anywhere else.

### Measurement

`lib/measure.ts` is pure maths — haversine distance and the spherical-excess area sum, both on the
WGS 84 **mean** radius so the two agree with each other. Measured against pyproj's ellipsoidal
geodesics: 0.12% short on distance, 0.23% long on area. Don't "improve" one without the other.

`hooks/useMeasure.ts` owns both the tool state and its Leaflet objects — it and `useTheme` are the
two exceptions to App owning state. Three things there are load-bearing:

- **It must be called after `useLayerSync`.** Effects run in hook order, and `useMeasure` switches
  `pointer-events: none` onto the layer panes `useLayerSync` creates. Called first, it misses the
  pane of a layer loaded while a tool is armed, and that layer keeps swallowing clicks.
- **That `pointer-events` flag must be restored on exit.** It is what lets a click land on a feature
  and still reach the map as a vertex; leak it and features silently stop being selectable.
- **A click is held `CLICK_DELAY` ms before committing**, so a double-click can cancel it and finish
  the shape instead — and the double-click then re-places that vertex itself, which is what ArcGIS
  and Leaflet.Draw do. Note browsers clamp timers to ~1 s in a background tab, so a driver script
  that measures this latency will read far more than the real 220 ms.

`MEASURE_COLORS` keys off `DARK_BASEMAPS` — the *tiles*, like the graticule, not the UI theme.

### The React ↔ Leaflet boundary

Leaflet is imperative and must not live in React state. `useLeafletMap` owns the map instance,
basemap swapping, the scale/cursor readout and the graticule; `useLayerSync` reconciles the
`layers` array into Leaflet objects. Everything Leaflet-owned is held in refs (`groups`,
`pendingFit`, the map itself) and mutated inside effects keyed on `[map, layers, selected]`.

Each layer gets its **own Leaflet pane** named `sv-<layerId>`, and reordering works by rewriting
pane `z-index` to `500 + (layers.length - index)` — the first layer in the sidebar paints on top.
Leaflet has no `removePane()`, so `useLayerSync` deletes the pane element by hand when a layer is
removed, or empty divs accumulate.

### Why proj4 is a direct dependency

shpjs bundles proj4 and *does* reproject to WGS 84 — but it handles a bad `.prj` two different and
both unsafe ways. `parseZip` calls `proj4(prj)` **uncaught**, so an unparseable projection file
aborts the whole archive load behind a misleading "corrupt shapefile" message; the loose-file path
swallows the same error and silently leaves coordinates in their source projection, dropping the
layer near (0, 0).

`lib/crs.ts` therefore parses the `.prj` itself *before* handing anything to shpjs — stripping it
from the archive and warning when proj4 cannot read it — and after parsing checks whether the
extent is plausibly degrees, reprojecting explicitly when it is not. It also determines the EPSG
code by probing proj4 for a WGS 84 identity round-trip, which is what lets the bundled sample's
ESRI-flavour `GCS_WGS_1984` (no `AUTHORITY` node in the WKT) report as EPSG:4326 rather than
"assumed". Do not "simplify" this away as redundant with shpjs.

### Dependency typing constraints

- **Never install `@types/shpjs`.** 3.4.7 describes shpjs 3/4 — a CommonJS `export =` namespace
  where `parseShp`/`parseDbf`/`combine` hang off the callable default. shpjs 6 is ESM with named
  exports and also accepts the `{ shp, dbf, cpg, prj }` object form this app relies on.
  `src/shpjs.d.ts` describes the real v6 surface.
- **Never install `@types/proj4`** — proj4 2.21 ships its own types.

### Gotchas that have already caused bugs

- **Never call one state setter inside another setter's updater.** React invokes updaters more
  than once under StrictMode, so a nested `setX` runs twice — this silently broke sort-direction
  toggling (flipped twice, net zero). Keep values that change together in one state object, and
  compute outside the updater when a side effect is needed.
- `html-to-image` inlines tile images, so **PNG export requires CORS-enabled basemaps** (CARTO and
  Esri both qualify). `lib/exportPng.ts` filters out `.leaflet-control-container` so zoom buttons
  and the attribution control stay out of the capture — the caption bar carries attribution
  instead. Tainted-canvas failures surface as an `AppError` telling the user to switch basemap.
- JSZip and html-to-image are **lazily imported** at their point of use to keep them out of the
  initial bundle; keep them that way.
- HMR after editing `App.tsx` leaves stale module instances that throw `ReferenceError` for
  removed identifiers and can wedge in-flight async work. Do a full reload — or test against
  `npm run preview` — before believing a dev-only failure is real.
- **PNG export timing is not a reliable signal.** `toCanvas` runs on the main thread, so polling it
  from a driver script makes it appear to hang — the same export measured 356 ms when left alone and
  12–40 s while being polled. Start it, wait without touching the page, then read the result.
- `matchMedia()` returns a **new** `MediaQueryList` object on every call, so a synthetic
  `dispatchEvent` on a fresh instance never reaches the listener `useTheme` registered on its own.
  There is no way to exercise the live OS-preference path from a driver script; verify it by hand.

### Sample data

`public/sample/Group08_Station.*` is a copy of `Task 02/Group08_Station.*`. The "Load sample data"
button fetches those five files and pushes them through the same shpjs path a dropped file takes,
so it exercises the real parser rather than a canned object. Re-copy both if the source data
changes; `.cpg` matters because it carries the DBF codepage.

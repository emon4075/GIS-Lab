# 🛰️ GIS Laboratory Assignment 2 — Complete Project Documentation

### GPS Data Collection and Point Shapefile Creation

**Course:** CSE 618 — Geographic Information System Lab
**Institution:** University of Chittagong
**Group:** 08 · **Assigned Area:** Shuttle Train Station Area
**Submission:** 19 July 2026

---

## 📌 At a Glance

> **Read this box first.** If you remember nothing else, remember these facts.

| | |
|---|---|
| 🎯 **What we were asked to do** | Collect GPS coordinates of 10 points in our assigned campus area, build an attribute table, turn it into an ESRI Point Shapefile, and design a printable map layout |
| 📍 **Our area** | Shuttle Train Station Area, University of Chittagong |
| 🔢 **Points collected** | **20** (the brief required 10 — we doubled it) |
| 🌐 **Coordinate system** | WGS 84, **EPSG:4326** (geographic — degrees) |
| 📦 **Deliverable** | `Group08_Station.shp` + `.shx` + `.dbf` + `.prj` + `.cpg` |
| 🗺️ **Software** | QGIS 3.44.11 "Solothurn" |
| 📐 **Survey extent** | 91.793344°E, 22.470325°N → 91.796453°E, 22.471326°N (≈320 m × 110 m) |
| 💻 **Extra work** | **ShapeView** — a browser-based shapefile viewer we built from scratch (React + Leaflet), no backend |

### 👥 Group 08 Members

| Name | Student ID |
|---|---|
| Emran | 23701019 |
| Emon | 23701028 |
| Fahim | 23701033 |
| Saad | 23701045 |
| Sieam | 23701071 |

### 🧠 The One-Sentence Summary

> *"We walked the Shuttle Train Station area with a phone GPS, recorded 20 landmark points as
> latitude/longitude with descriptive attributes, imported them into QGIS as a delimited-text
> layer, exported them as an ESRI Point Shapefile in EPSG:4326, produced a labelled A4 map layout —
> and then built a web application that parses that same shapefile entirely in the browser."*

---

## 🎯 The Assignment

The lab brief (`GIS Lab Task-2 (Group project).pdf`) set four connected tasks:

| Task | Requirement |
|---|---|
| **Task 1** | Field data collection — record latitude & longitude of **10 different locations** in the assigned area |
| **Task 2** | Prepare attribute data — organise the points into a table with 6 specified columns |
| **Task 3** | Create a Point Shapefile — add the attribute fields, insert the collected coordinates |
| **Task 4** | Prepare a map layout — showing point locations and labels for point names |

### 🏫 Area Assignment (all groups)

| Group | Area | | Group | Area |
|---|---|---|---|---|
| 1 | Central Field | | 6 | Botanical Garden Area |
| 2 | Central Library Area | | 7 | Central Mosque Area |
| 3 | Faculty of Engineering Area | | **8** | **Shuttle Train Station Area** ⬅ *us* |
| 4 | Faculty of Science Area | | 9 | Shaheed Abdur Rab Hall Area |
| 5 | Shaheed Minar Area | | 10 | Medical Centre Area |

---

## 🛰️ Part 1 · Field Data Collection (Task 1)

### What We Did

We physically walked the Shuttle Train Station area on the University of Chittagong campus and
recorded the geographic coordinates of distinct, identifiable landmarks — platform corners,
entrances, the mosque, the police box, shops, the ATM booth, the washroom.

### 📱 Method

| Step | Detail |
|---|---|
| **Instrument** | Smartphone GPS receiver (works without mobile data — GPS is a *receive-only* satellite signal) |
| **App** | Google Maps — long-press a location and the coordinates appear at the top of the screen |
| **Format recorded** | Decimal degrees to **6 decimal places** (e.g. `22.471064, 91.796374`) |
| **Recording** | Written in a notebook in the field, then typed into a spreadsheet |
| **Photos** | A photo taken at each point, so we could match points to names later |

### 🤔 Why 20 points instead of 10?

The brief asked for a minimum of 10. We recorded 20 because the station area has more than 10
meaningful landmarks, and a denser survey produces a map that actually traces the *shape* of the
station — the platform edge, the road boundary, the entrances — rather than 10 scattered dots.
**Exceeding a minimum is never a defect**, but be ready to say clearly that the requirement was 10.

### 📏 Accuracy — be honest about this

A consumer smartphone GPS under open sky is accurate to roughly **3–5 metres** (it can degrade to
10 m+ near buildings, under tree cover, or where signals bounce off walls — *multipath error*).

So our coordinates are recorded to 6 decimal places (≈0.11 m of precision) but are only accurate
to a few metres. **Precision ≠ accuracy.** Precision is how many digits you write down; accuracy is
how close you actually are. Survey-grade accuracy (centimetres) needs differential GPS or RTK
equipment, which was not part of this assignment.

---

## 📊 Part 2 · Preparing the Attribute Table (Task 2)

Geometry alone is meaningless — a dot at 22.471064°N tells you nothing. The **attribute table** is
what turns a coordinate into information.

### 🗂️ The Six Required Columns

| Column | Data Type | What it holds | Example |
|---|---|---|---|
| `Point_ID` | Number (integer) | Unique identifier, 1…20 | `1` |
| `Point_Name` | Text | Short descriptive name | `Station South-East Corner` |
| `Latitude` | Decimal number | North–south position | `22.471064` |
| `Longitude` | Decimal number | East–west position | `91.796374` |
| `Category` | Text | Type of feature | `Rail Line` |
| `Description` | Text | Free-text note | `End of station platform South-East end` |

### ⚠️ Rules we had to follow

- **No spaces in column names.** `Point_ID` ✅ — `Point ID` ❌. Use underscores. Shapefile
  attribute names cannot contain spaces.
- **Format the coordinate columns as Number with 6 decimals** before typing, otherwise Excel
  silently rounds `22.471064` to `22.47` and destroys the survey.
- **No blank cells.** A null in a coordinate column produces a feature with no geometry.

### 📐 Why 6 decimal places?

One degree of latitude ≈ 111,320 m. Therefore:

| Decimal places | Ground precision | Useful for |
|---|---|---|
| 2 | ~1.1 km | Which city |
| 4 | ~11 m | Which building |
| **6** | **~0.11 m** | **Which corner of a platform** ⬅ our choice |
| 8 | ~1 mm | Beyond any GPS ability |

6 decimals is the standard choice: finer than the GPS can actually resolve, so we never lose
information to rounding, but not absurdly over-specified.

### 📄 Our source file

`Task 02/GIS Station Map - Sheet1.csv` — 20 data rows plus a header row. This CSV is the
**single source of truth** for the survey; every later artefact is derived from it.

> 🐛 **Note the typo, because the examiner might.** Our CSV header spells the column
> `Longititude` (an extra "ti"). This is carried through into the shapefile — see Part 3.

---

## 🗺️ Part 3 · Creating the Point Shapefile in QGIS (Task 3)

### Two possible methods

| | Method A — Manual digitising | Method B — CSV import ⬅ **we used this** |
|---|---|---|
| **How** | `Layer → Create Layer → New Shapefile Layer`, define fields by hand, toggle editing, click each point on the canvas, then correct each one's x/y in the Vertex Editor | `Layer → Add Layer → Add Delimited Text Layer`, point it at the CSV, then export to shapefile |
| **Speed** | Slow — 20 points × (click + type 6 values + fix coordinates) | Fast — one dialog |
| **Error risk** | High — every coordinate is retyped by hand | Low — coordinates are never retyped |
| **Teaching value** | Shows what a shapefile *is* | Shows the real-world workflow |

**We chose Method B** because the coordinates already existed in a spreadsheet. Retyping 40
numbers by hand would have introduced transcription errors for no benefit. Method A's points also
land wherever you happen to click and then have to be dragged to their true positions — an
error-prone extra step.

### 🔧 The steps we actually ran

**Step 1 — Import the CSV as a layer**

```
Layer → Add Layer → Add Delimited Text Layer…
  File name .................... GIS Station Map - Sheet1.csv
  File Format .................. CSV (comma separated values)
  Record and Fields Options .... ☑ First record has field names
  Geometry Definition .......... ● Point coordinates
      X field .................. Longititude      ← X is LONGITUDE
      Y field .................. Latitude         ← Y is LATITUDE
  Geometry CRS ................. EPSG:4326 — WGS 84
→ Add, then Close
```

> 🧭 **X = Longitude, Y = Latitude.** This is the single most common mistake in the whole
> assignment. Longitude is the *horizontal* (east–west) axis, so it is X. Latitude is *vertical*
> (north–south), so it is Y. Swap them and Chittagong (22°N, 91°E) lands at 91°N, 22°E — in the
> Arctic Ocean north of Russia.

**Step 2 — Add an OpenStreetMap basemap to verify**

`Browser Panel → XYZ Tiles → OpenStreetMap` (double-click), then drag our points layer above it.
Right-click the layer → **Zoom to Layer**. Our 20 dots appeared exactly on the station platform —
that visual check is the proof the coordinates are right.

**Step 3 — Export to a permanent shapefile**

A delimited-text layer is *temporary* — it only lives while the CSV exists at that path. To make it
permanent:

```
Right-click layer → Export → Save Features As…
  Format ....................... ESRI Shapefile
  File name .................... Group08_Station
  CRS .......................... EPSG:4326 — WGS 84
→ OK
```

### 📦 What QGIS wrote out — the five files

A "shapefile" is not one file. It is a **file set** that must always travel together:

| File | Size | Purpose | Mandatory? |
|---|---|---|---|
| `Group08_Station.shp` | 660 B | **The geometry** — the actual coordinate pairs | ✅ Required |
| `Group08_Station.shx` | 260 B | **The index** — byte offset of each record in the `.shp` | ✅ Required |
| `Group08_Station.dbf` | 16,646 B | **The attribute table** — dBASE format | ✅ Required |
| `Group08_Station.prj` | 145 B | **The projection** — the CRS as WKT text | ⚠️ Optional but essential |
| `Group08_Station.cpg` | 5 B | **The codepage** — character encoding of the `.dbf` (`UTF-8`) | ⚠️ Optional |

> 📮 **Submit all five.** Handing in only the `.shp` is like handing in a book's spine — there is
> no geometry index, no attributes, and no way to know what coordinate system the numbers are in.

### 🗃️ What ended up in our `.dbf`

Reading the actual binary header of our delivered file:

| Field name | Type | Length | Decimals |
|---|---|---|---|
| `Point_ID` | `N` (numeric) | 10 | 0 |
| `Point_Name` | `C` (character) | 254 | 0 |
| `Latitude` | `N` (numeric) | 24 | 15 |
| `Longititud` | `N` (numeric) | 24 | 15 |
| `Category` | `C` (character) | 254 | 0 |
| `Descriptio` | `C` (character) | 254 | 0 |

**Three things to be able to explain here:**

1. **`Longititud` and `Descriptio` are truncated.** The dBASE format caps field names at
   **10 characters**. `Longititude` (11 chars) → `Longititud`; `Description` (11 chars) →
   `Descriptio`. QGIS truncated them silently on write.
2. **The lengths are 254 and 24, not the 100/50/200 we planned.** Because we used Method B, QGIS
   *inferred* the types from the CSV rather than us declaring them. It chose the maximum safe
   width for text (254, the dBASE limit) and full double precision for the numbers (24 digits,
   15 decimal places).
3. **Latitude/Longitude appear twice** — once as geometry inside the `.shp`, once as attribute
   columns in the `.dbf`. That is intentional redundancy from the CSV import; the geometry is
   authoritative, the columns are human-readable.

### 🌐 What ended up in our `.prj`

```
GEOGCS["GCS_WGS_1984",
  DATUM["D_WGS_1984",
    SPHEROID["WGS_1984",6378137.0,298.257223563]],
  PRIMEM["Greenwich",0.0],
  UNIT["Degree",0.0174532925199433]]
```

Reading it piece by piece:

| Element | Value | Meaning |
|---|---|---|
| `GEOGCS` | — | This is a **geographic** CRS (angular units), not a projected one |
| `SPHEROID` | 6378137.0, 298.257223563 | Earth's semi-major axis in metres, and inverse flattening |
| `PRIMEM` | Greenwich, 0.0 | Longitude is measured from Greenwich |
| `UNIT` | Degree, 0.0174532925199433 | 1 degree = π/180 radians |

> ⚠️ **There is no `AUTHORITY["EPSG","4326"]` node.** This is ESRI-flavour WKT. The file describes
> WGS 84 perfectly but never states its EPSG code. Software must *infer* that this is EPSG:4326 by
> comparing the datum parameters — which is exactly the problem our web app had to solve (see
> Part 5).

---

## 🖨️ Part 4 · Preparing the Map Layout (Task 4)

### 🎨 Step 1 — Symbology

`Layer Properties → Symbology`: point size set to **4.0 mm** in a strong, high-contrast colour so
the dots read clearly against the OpenStreetMap basemap.

### 🏷️ Step 2 — Labelling

`Layer Properties → Labels`:

| Setting | Value | Why |
|---|---|---|
| Mode | Single Labels | One label per feature |
| Label with | `Point_Name` | The requirement: "labels for point names" |
| Font | Arial, 8 pt, Bold | Legible at A4 print size |
| Placement | Around Point | Sits beside the dot, not on top of it |
| Rendering | ☑ Draw text buffer, 1 mm, white | A white halo so text stays readable over any basemap colour |

### 📄 Step 3 — The Print Layout

`Project → New Print Layout…` → named **`Group08_Map_Layout`**. The Print Layout Editor is a
separate page-design window; the map canvas is *live data*, the layout is the *printable document*.

Items placed on the A4 page:

| Item | Purpose |
|---|---|
| 🗺️ **Map frame** | The map itself; extent matched to the main canvas, scale tuned to fill the page |
| 🔠 **Title** | "GPS Survey — Shuttle Train Station Area, University of Chittagong, Group 8", 18–20 pt bold, centred |
| 🧭 **North arrow** | Orientation reference — a map without one is ambiguous |
| 📏 **Scale bar** | Single/Double Box style, 4 segments — lets a reader measure real distance |
| 🔑 **Legend** | Auto-update off, OpenStreetMap removed, our layer renamed to "GPS Survey Points" |
| ℹ️ **Group information** | "Group: 8 \| Area: Shuttle Train Station \| Submitted: 19 July 2026" |

### ✅ Final checklist (what a complete map layout must have)

- [x] All points visible
- [x] Point names labelled
- [x] Map title
- [x] North arrow
- [x] Scale bar
- [x] Legend
- [x] Group information
- [x] Background basemap visible

Exported as **`Group08_Map_Layout.png`** and **`Map.pdf`**.

### 🧩 A CRS subtlety in the project file

Our QGIS project (`Group08.qgz`) contains **two** coordinate systems:

- **EPSG:4326** — our data layer (`Group08_Station`, geographic degrees)
- **EPSG:3857** — Web Mercator, used by the OpenStreetMap XYZ tile layer

QGIS reprojects on the fly so both display together. This is normal and correct: web tile services
are almost universally served in Web Mercator, while survey data is stored in the CRS it was
captured in.

---

## 🔬 Anatomy of Our Shapefile (bonus depth)

This section is where you can genuinely impress an examiner. We inspected the actual bytes of our
own delivered files, and **every file size is exactly predictable from the format specification.**

### 📐 The `.shp` file — 660 bytes

```
┌────────────────────────────────────┐
│ 100-byte fixed header              │
│   bytes  0–3   File code 9994      │  (big-endian, always 0x0000270A)
│   bytes 24–27  File length         │  (big-endian, in 16-bit WORDS)
│   bytes 28–31  Version 1000        │  (little-endian)
│   bytes 32–35  Shape type 1        │  (little-endian, 1 = Point)
│   bytes 36–67  Bounding box        │  (4 × double: Xmin Ymin Xmax Ymax)
├────────────────────────────────────┤
│ Record 1  · 8-byte header + 20 B   │
│ Record 2  · 8-byte header + 20 B   │
│    …                               │
│ Record 20 · 8-byte header + 20 B   │
└────────────────────────────────────┘
```

**The arithmetic:**

```
100  (header)
+ 20 records × 28 bytes  (8-byte record header + 4-byte shape type + 2 × 8-byte double)
= 100 + 560
= 660 bytes ✅  ← exactly our file size
```

> 🤯 **The mixed-endian quirk.** The shapefile header stores the file code and file length in
> **big-endian**, but the version, shape type and all geometry in **little-endian**. This is a
> genuine historical oddity of the 1998 ESRI specification, and a classic "do you actually
> understand the format?" question.

### 🔢 Shape type codes — and why they are not GeoJSON types

Byte 32 of the header holds the shape type. **Ours is `1` — Point.** The full set:

| Code | Type | | Code | Type | | Code | Type |
|---:|---|---|---:|---|---|---:|---|
| 0 | Null | | 11 | PointZ | | 21 | PointM |
| **1** | **Point** ⬅ ours | | 13 | PolyLineZ | | 23 | PolyLineM |
| 3 | PolyLine | | 15 | PolygonZ | | 25 | PolygonM |
| 5 | Polygon | | 18 | MultiPointZ | | 28 | MultiPointM |
| 8 | MultiPoint | | | | | 31 | MultiPatch |

> ⚠️ **There is no "MultiPolygon" and no "LineString" in this list.** Those are **GeoJSON** type
> names, from a completely different specification. A shapefile stores a *Polygon* (5) whose record
> may contain several exterior rings; converting that to GeoJSON produces a `MultiPolygon`. So the
> same dataset is legitimately called "Polygon" by the file and "MultiPolygon" by the GeoJSON
> model — see Q37 and Q38.

**ShapeView shows both**, precisely so they cannot be confused: a `Geometry` row giving the GeoJSON
type and its feature count, and a `Shape type` row giving the code read from byte 32 of the header.

### 📇 The `.shx` file — 260 bytes

```
100  (identical 100-byte header)
+ 20 records × 8 bytes  (4-byte offset + 4-byte content length)
= 100 + 160
= 260 bytes ✅
```

**Why does `.shx` exist?** Records in a `.shp` are variable length (a polygon with 500 vertices is
far longer than a point). Without an index, finding feature #17 means reading records 1–16 first.
The `.shx` lets software jump straight to any feature's byte offset — **random access instead of
sequential scanning.**

### 🗃️ The `.dbf` file — 16,646 bytes

```
Header:  32  (file header)
       + 6 fields × 32 bytes  (one 32-byte descriptor per field)
       + 1  (0x0D terminator)
       = 225 bytes ✅

Record:  1   (deletion flag — a space, or '*' if deleted)
       + 10   Point_ID
       + 254  Point_Name
       + 24   Latitude
       + 24   Longititud
       + 254  Category
       + 254  Descriptio
       = 821 bytes ✅

Total:  225 + (20 × 821) + 1 (0x1A end-of-file marker)
      = 225 + 16,420 + 1
      = 16,646 bytes ✅  ← exactly our file size
```

> 💡 **Why is the `.dbf` 25× larger than the `.shp`?** Because dBASE is a **fixed-width** format.
> `Point_Name` reserves 254 bytes for every record even when the name is 18 characters — the rest
> is padded with spaces. Our geometry is tiny (20 points), our text fields are maximally wide.
> This is a real limitation of the shapefile format, not a mistake.

### 🔤 The `.cpg` file — 5 bytes

Contains the literal text `UTF-8`. The dBASE header has a "language driver" byte for encoding, but
in our file it is `0x00` (unset) — so the `.cpg` sidecar is what tells software how to decode the
text fields. Without it, non-ASCII characters can be misread.

---

## 💻 Part 5 · ShapeView — The Web Application

### 🤷 Why build this?

The assignment ends at Task 4. ShapeView is additional work: a **browser-based shapefile viewer**
that reads our `Group08_Station` file set — and any other shapefile — with no server, no upload
and no installation.

**The motivation:** to open a shapefile today you need QGIS (a 1–2 GB install). ShapeView opens one
in a browser tab. The file never leaves your machine — all parsing happens in JavaScript on the
client, which matters for survey data you may not want to upload anywhere.

### 🧰 The stack

| Library | Version | Job |
|---|---|---|
| **React** | 19.2 | UI rendering and state |
| **Vite** | 7.1 | Build tool and dev server |
| **TypeScript** | 5.9 | Static typing |
| **Leaflet** | 1.9.4 | The interactive map |
| **shpjs** | 6.2.0 | Parses `.shp`/`.dbf`/`.shx` → GeoJSON |
| **proj4** | 2.21 | CRS identification and reprojection |
| **JSZip** | 3.10.1 | Reads zipped shapefile archives |
| **html-to-image** | 1.11.13 | Renders the map to a PNG |

Output: a **536 KB** JavaScript bundle (**169 KB** gzipped) plus a 97 KB JSZip chunk loaded only
when a `.zip` is actually opened. Deploys as static files — no backend at all.

### ✨ What it does

| Feature | Detail |
|---|---|
| 📂 **Load** | Drag-and-drop a `.zip`, or select loose `.shp` + `.shx` + `.dbf` (+ `.prj`, `.cpg`) files. A bundled copy of our own dataset loads through the identical code path |
| 🗺️ **Map** | Four basemaps (light / dark / terrain / imagery), optional graticule with degree labels, live cursor coordinates, zoom level, and a nice-number scale bar |
| 🎨 **Layers** | Multiple layers, reorderable, with visibility toggles and per-layer symbology (fill, stroke, opacity, stroke width, point radius) |
| 📋 **Attribute table** | Searchable across all fields, sortable columns, **two-way selection** — click a point on the map and its row scrolls into view; click a row and the map flies to the point |
| 📊 **Metadata** | File size, GeoJSON geometry type with its feature count, the **shape type code read from the `.shp` header**, CRS with EPSG code, extent, and inferred attribute-field types |
| 📏 **Measure** | Distance along a path, area and perimeter of a polygon, or the coordinates of a single point — with a unit dropdown (metres → nautical miles; m² → square miles). Geodesic, not measured in screen pixels |
| 💾 **Export** | The layer as GeoJSON, or the map view as a PNG with a caption bar carrying layer name, zoom, scale and basemap attribution |
| 🌓 **Dark mode** | Follows the operating system by default, remembers a manual choice |

### 🏛️ Architecture — the five decisions worth defending

**1️⃣ One owner for all state**

`App.tsx` holds every piece of application state and passes it down as props. No Redux, no Context,
no store. For an app this size, a single owner means there is exactly one place to look when
something is wrong. The `Layer` object is the single source of truth for a loaded dataset — its
GeoJSON, geometry counts, field types, CRS, extent and symbology.

**2️⃣ Three load paths, one construction point**

Zip archive, loose files and the bundled sample are three different entry points, but all three
converge on one private `buildLayer()` function in `lib/loadShapefile.ts`. Validation, field-type
inference, extent computation, CRS handling and colour assignment therefore happen in **exactly one
place** — so a fix applies to all three sources automatically.

**3️⃣ The `__fid` join key**

Every feature is stamped with an integer `__fid` at load time. That single field is what makes
map↔table selection work in both directions: the map knows which row to scroll to, the table knows
which shape to highlight. It is stripped again on GeoJSON export so it never pollutes the output.

**4️⃣ Leaflet lives outside React**

Leaflet is an *imperative* library — you call `map.addLayer()`, it mutates the DOM. React is
*declarative*. Mixing them naively causes double-rendering bugs. So every Leaflet object lives in a
`useRef`, never in React state, and effects reconcile the `layers` array into Leaflet objects.

Each layer also gets its **own Leaflet pane** named `sv-<layerId>`, and reordering works by
rewriting the pane's `z-index`. (Leaflet has no `removePane()`, so the pane element must be deleted
by hand when a layer is removed — otherwise empty `<div>`s accumulate.)

**5️⃣ Why proj4 is a separate dependency**

This is the most interesting engineering problem in the project, and it comes straight from our own
data.

shpjs already bundles proj4 and *does* reproject — but it handles a `.prj` it cannot read in two
different, both unsafe, ways: the zip path crashes the entire load behind a misleading
"corrupt shapefile" message, while the loose-file path swallows the error silently and leaves the
layer sitting near (0, 0) in the Gulf of Guinea.

So `lib/crs.ts` parses the `.prj` **itself, first**, and:

- warns and strips an unreadable `.prj` instead of crashing;
- checks after parsing whether the extent is plausibly in degrees, and reprojects explicitly if not;
- determines the EPSG code by **probing proj4 for a WGS 84 identity round-trip** — feeding known
  coordinates through the transform and checking they come back unchanged.

That last point is why ShapeView reports our dataset as **EPSG:4326** rather than "assumed", even
though our `.prj` has no `AUTHORITY` node. It recognises WGS 84 by behaviour rather than by label.

### 🌓 How theming works

Every colour is a CSS custom property on `:root`, with the dark palette as a single
`[data-theme='dark']` override — so there is no theme prop threaded through any component. The
preference is read from `localStorage`, falling back to the OS `prefers-color-scheme`, and a tiny
inline script in `index.html` stamps the theme before the bundle loads so a dark preference never
flashes light.

---

## 🧪 Live Demo Script (90 seconds)

If asked to *show* the work, run this sequence — it hits every feature in order.

| # | Action | Say this |
|---|---|---|
| 1 | Click **Load sample data** | "This is our own Group 08 station file, parsed in the browser — nothing is uploaded" |
| 2 | Point at the metadata panel | "20 point features, EPSG:4326, and there's our extent" |
| 3 | Click a point on the map | "Selection is two-way — the attribute row scrolls into view" |
| 4 | Click a different table row | "…and the reverse: the map flies to that feature" |
| 5 | Drag the **Fill opacity** slider | "Symbology is live, per layer" |
| 6 | Click **AREA**, trace the station, double-click | "Measurement is geodesic — area and perimeter, in whatever unit you pick" |
| 7 | Toggle **GRATICULE** | "Latitude/longitude grid with degree labels" |
| 8 | Switch basemap to **IMAGERY** | "You can see the points sit exactly on the platform" |
| 9 | Click **Export map PNG** | "Exports with a caption bar carrying scale and attribution" |
| 10 | Click the ☾ toggle | "Dark mode — follows your OS by default" |
| 11 | Click the **Group 08** badge | "And our team details" |

---
## ❓ Questions & Answers

> Answers are written to be **spoken in 10–20 seconds**. Lead with the direct answer, then the
> supporting number.

### 🟢 Tier 1 — Fundamentals

**Q1. What is GIS?**
A Geographic Information System is software for capturing, storing, analysing and displaying data
that has a location attached. The defining feature is that every record has a *where* as well as a
*what*.

**Q2. What is a shapefile?**
A vector data format created by ESRI in the early 1990s for storing geometry (points, lines or
polygons) together with its attribute table. Despite the singular name, it is a set of files that
must travel together.

**Q3. Why does a shapefile need five files?**
`.shp` holds the geometry; `.dbf` holds the attribute table; `.shx` is the index that maps record
number to byte offset in the `.shp`; `.prj` states the coordinate reference system; `.cpg` states
the text encoding of the `.dbf`. Ours are 660 / 16,646 / 260 / 145 / 5 bytes.

**Q4. Which of the five are mandatory?**
`.shp`, `.shx` and `.dbf` — without any one of them the file will not open. `.prj` and `.cpg` are
technically optional, but omitting `.prj` means nobody knows what the coordinates mean.

**Q5. What is an attribute table?**
The tabular data attached to the geometry — one row per feature, one column per attribute. Ours has
20 rows and 6 columns. It is what turns a dot into "Station Mosque, a Mosque, at the north side".

**Q6. What is a coordinate reference system?**
A definition of how numbers map to positions on the Earth. It specifies a datum (the model of the
Earth's shape), a prime meridian, and units. Without one, "22.47, 91.79" is just two numbers.

**Q7. What is WGS 84?**
The World Geodetic System 1984 — the global datum used by GPS satellites, Google Maps, and most web
mapping. Its EPSG code is 4326. Because our coordinates came from a phone GPS, WGS 84 is the
natural and correct choice.

**Q8. What does EPSG:4326 mean?**
EPSG is a registry of coordinate systems, originally by the European Petroleum Survey Group. 4326
is the registry number for WGS 84 in geographic (latitude/longitude, degrees) form.

**Q9. What is the difference between latitude and longitude?**
Latitude measures north–south from the Equator, −90° to +90°. Longitude measures east–west from
Greenwich, −180° to +180°. Chittagong is at about 22.47°N, 91.79°E.

**Q10. What is a datum, and how does it differ from a projection?**
A datum models the Earth's shape and size (an ellipsoid plus its positioning). A projection is a
mathematical method for flattening that curved surface onto a plane. Our data is *unprojected* —
it is stored in angular degrees on the WGS 84 ellipsoid.

**Q11. What is vector vs raster data?**
Vector data stores discrete features as coordinates — points, lines, polygons. Raster data stores a
grid of cells, like a satellite image or elevation model. Our survey is vector; the OpenStreetMap
basemap behind it is raster tiles.

**Q12. What is QGIS?**
A free, open-source desktop GIS. We used version 3.44.11 "Solothurn". It is the open alternative to
ArcGIS and reads and writes shapefiles natively.

---

### 🔵 Tier 2 — Our Method

**Q13. Walk me through your workflow from start to finish.**
We surveyed 20 landmarks in the Shuttle Train Station area with a phone GPS, recorded them in a
spreadsheet with six attribute columns, imported the CSV into QGIS as a delimited-text layer with
X=Longitude and Y=Latitude in EPSG:4326, exported that to an ESRI Point Shapefile, styled and
labelled the points, and built an A4 print layout with a title, north arrow, scale bar and legend.

**Q14. Why did you choose Method B (CSV import) over manual digitising?**
Because the coordinates already existed in a spreadsheet. Method A requires clicking each point on
a blank canvas and then correcting its x/y by hand in the Vertex Editor — 40 numbers retyped, each
a chance to make a transcription error. Method B never retypes a coordinate.

**Q15. In the import dialog, which field goes in X and which in Y?**
X is Longitude, Y is Latitude. X is the horizontal axis, so it takes the east–west value.

**Q16. What happens if you swap them?**
Your points land at 91°N, 22°E — in the Arctic Ocean north of Russia instead of Bangladesh. The
visual check against a basemap is exactly how you catch this: if the points are not on campus,
something is wrong.

**Q17. Why did you set the CRS to EPSG:4326 and not something else?**
Because that is the CRS the data was *captured in*. A phone GPS reports WGS 84 latitude/longitude.
Declaring anything else would mean claiming the numbers mean something they do not.

**Q18. Why add an OpenStreetMap basemap?**
Two reasons. It verifies the coordinates are correct — the points must land on the actual station.
And it gives the printed map geographic context, so a reader can see the roads and buildings around
the surveyed points.

**Q19. Your project file has both EPSG:4326 and EPSG:3857. Why two?**
Our data layer is 4326 (geographic degrees). The OpenStreetMap tile layer is 3857, Web Mercator,
which is what essentially all web tile services use. QGIS reprojects on the fly so both display
together. This is normal, not an error.

**Q20. What is Web Mercator (EPSG:3857) and why do web maps use it?**
A cylindrical projection that is *conformal* — it preserves local angles and shapes, so a square
building looks square at every zoom level. Its cost is enormous area distortion near the poles.
Web maps accept that trade because navigation cares about shape, not area.

**Q21. Why was the CSV import layer "temporary"?**
A delimited-text layer is just a live view of the CSV file — it holds no data of its own. If the
CSV moves or is deleted, the layer breaks. `Export → Save Features As…` writes a real, self-contained
shapefile.

**Q22. Why must column names have no spaces?**
The shapefile attribute format does not permit them. QGIS will reject or mangle a name like
"Point ID". The convention is underscores: `Point_ID`.

**Q23. How did you label the points?**
Layer Properties → Labels → Single Labels, labelling with the `Point_Name` field, Arial 8 pt bold,
placement "Around Point", with a 1 mm white text buffer so the text stays readable over any
basemap colour.

**Q24. What must a complete map layout contain?**
Title, the map frame itself, north arrow, scale bar, legend, and identifying information. Ours adds
the group number, area and submission date. Those elements are what make a map interpretable by
someone who was not there.

**Q25. Why does a map need a scale bar rather than a stated ratio like 1:5000?**
Because a printed or on-screen map can be resized. A stated ratio becomes wrong the moment the
image is scaled; a graphic scale bar scales with it and stays correct.

**Q26. Why a north arrow?**
Orientation is not guaranteed. Maps are conventionally north-up but not always, and without an
explicit indicator a reader cannot know which way the map is oriented.

---

### 🟠 Tier 3 — Our Data (be ready for these)

**Q27. How many points did you collect, and how many were required?**
The brief required 10. We collected 20. The station area had more than 10 meaningful landmarks, and
a denser survey traces the actual shape of the platform and road boundary.

**Q28. What is the extent of your survey?**
From 91.793344°E, 22.470325°N to 91.796453°E, 22.471326°N — roughly 320 m east–west by 110 m
north–south. That is the bounding box stored in our `.shp` header.

**Q29. What kinds of features did you record?**
Platform corners, station road corners, four entrances, the station mosque, the police box, the
washroom, a Dutch Bangla Bank ATM booth, and three shops — Station Tola, Kalam Store and Longor
Khana.

**Q30. Why is one of your fields called `Longititud`?**
Two reasons stacked. Our CSV header was already misspelt "Longititude", and the dBASE format caps
field names at 10 characters, so QGIS truncated the eleventh. `Description` was truncated to
`Descriptio` for the same reason.

**Q31. Your `Point_Name` field is 254 characters wide. Why so large?**
Because we used the CSV import path, QGIS inferred the field widths rather than us declaring them,
and it chose 254 — the dBASE maximum for a character field — as the safe default. Had we used
Method A we would have declared 100.

**Q32. Your `Latitude` field is N(24,15). What does that mean?**
Numeric, 24 characters wide, 15 of them after the decimal point. That is full IEEE double
precision. It is far more precision than a phone GPS can justify, but it guarantees nothing is lost
to rounding.

**Q33. Why is the `.dbf` 16,646 bytes when the `.shp` is only 660?**
Because dBASE is fixed-width. Each record reserves 821 bytes regardless of content — 254 bytes for
`Point_Name` even when the name is 18 characters, padded with spaces. 20 records × 821 + a 225-byte
header + 1 terminator = 16,646 bytes exactly.

**Q34. Can you show that the `.shp` size is what the specification predicts?**
Yes. A 100-byte header, then 20 point records at 28 bytes each — an 8-byte record header, a 4-byte
shape type, and two 8-byte doubles for X and Y. 100 + 560 = 660 bytes, which is exactly the file
size.

**Q35. What is in the first 100 bytes of a `.shp`?**
The file code 9994, the file length, version 1000, the shape type, and the bounding box as four
doubles. Notably the file code and length are stored **big-endian** while everything else is
little-endian — a historical quirk of the 1998 specification.

**Q36. What is the shape type of your file?**
Type 1 — Point. The shapefile format has separate type codes for PolyLine (3), Polygon (5),
MultiPoint (8), and Z/M variants. A single shapefile can hold **only one** geometry type.

**Q37. ShapeView shows `MultiPolygon (1)` for another file. Isn't MultiPolygon shape type 5?**
Two different things are being confused there. The bracketed number was a **feature count**, not a
type code — one feature. And MultiPolygon is not a shapefile shape type at all: the specification
has Polygon (5) and no MultiPolygon. MultiPolygon is a **GeoJSON** type, and ShapeView displays
GeoJSON because shpjs converts the shapefile before the app ever sees it. *(The app now prints
“MultiPolygon — 1 feature” and a separate “Shape type: 5 — Polygon” row so the two cannot be
mixed up.)*

**Q38. So what turns a shapefile Polygon into a GeoJSON MultiPolygon?**
The ring structure. One shapefile Polygon record can hold any number of rings; by the ESRI
convention clockwise rings are exterior and counter-clockwise rings are holes. One exterior ring
becomes a GeoJSON `Polygon`; more than one becomes a `MultiPolygon`. The Bangladesh ADM0 file is a
single record containing 16 rings, **all 16 exterior** (the mainland plus 15 islands), so it
converts to one MultiPolygon with 16 parts.

**Q39. Why does the `.shx` exist if the `.shp` already has all the data?**
Because `.shp` records are variable length. Without an index, reaching feature 17 means reading
features 1–16 first. The `.shx` stores each record's byte offset in 8 bytes, giving random access.
Ours is 100 + 20×8 = 260 bytes.

**Q40. What is the `.cpg` file for?**
It declares the character encoding of the `.dbf` — ours contains the text `UTF-8`. The dBASE header
has a language-driver byte for this, but in our file it is unset (`0x00`), so the `.cpg` sidecar is
what tells software how to decode text correctly.

**Q41. What is in your `.prj` file?**
ESRI WKT describing WGS 84: a `GEOGCS` named `GCS_WGS_1984`, the `D_WGS_1984` datum, the WGS_1984
spheroid with semi-major axis 6378137 m and inverse flattening 298.257223563, Greenwich as prime
meridian, and degrees as the unit.

**Q42. Your `.prj` never says "4326". So how does software know?**
It does not — it has to infer it. There is no `AUTHORITY` node in ESRI-flavour WKT. Software
compares the datum and spheroid parameters against known definitions. Our web app does it by
feeding test coordinates through the transform and checking they round-trip unchanged, which
identifies WGS 84 by behaviour rather than by label.

**Q43. Latitude and longitude appear both as geometry and as attribute columns. Is that a mistake?**
No — it is a side effect of the CSV import path, where the source columns are carried through as
attributes as well as being used to build the geometry. The geometry is authoritative; the columns
are convenient for reading in a table.

---

### 🔴 Tier 4 — The Web Application

**Q44. What is ShapeView and why did you build it?**
A browser-based shapefile viewer. Opening a shapefile normally requires QGIS, a 1–2 GB install.
ShapeView opens one in a browser tab, and because all parsing happens client-side the file never
leaves your machine.

**Q45. Where does the parsing happen? Is there a server?**
Entirely in the browser, in JavaScript. There is no backend at all — it builds to static files. The
shapefile is read with the File API and parsed in memory.

**Q46. Which library parses the shapefile?**
shpjs, version 6.2. It reads the `.shp`, `.dbf` and `.prj` and produces GeoJSON, which Leaflet can
then render.

**Q47. shpjs already includes proj4. Why did you add proj4 separately?**
Because shpjs handles an unreadable `.prj` badly, in two different ways: the zip path crashes the
whole load with a misleading "corrupt shapefile" error, and the loose-file path swallows the error
silently and leaves the layer near (0, 0). We parse the `.prj` ourselves first, so we can warn and
recover instead of crashing or lying.

**Q48. How does clicking a point on the map highlight the right table row?**
Every feature is stamped with an integer `__fid` when it loads. That one field is the join key in
both directions — map to table and table to map. It is stripped again on GeoJSON export.

**Q49. Why does each layer get its own Leaflet pane?**
Panes are how Leaflet controls draw order. Giving each layer its own pane lets us reorder layers by
rewriting a single `z-index` value instead of removing and re-adding geometry.

**Q50. Why is Leaflet kept out of React state?**
Leaflet is imperative and mutates the DOM directly; React is declarative and owns its DOM. Putting
Leaflet objects in React state causes double-creation and stale-reference bugs. They live in refs,
and effects reconcile the layer array into them.

**Q51. Why is JSZip loaded lazily?**
It is 97 KB and only needed when someone opens a `.zip`. Loading it on demand keeps it out of the
initial bundle — 536 KB total, 169 KB gzipped.

**Q52. How does the PNG export work?**
`html-to-image` renders the live map DOM to a canvas, then we draw a caption bar underneath with
the layer name, zoom, scale and basemap attribution. It requires CORS-enabled basemap tiles,
otherwise the browser taints the canvas and blocks the export.

**Q53. How does dark mode work?**
Every colour is a CSS custom property on `:root`, with a single `[data-theme='dark']` override
block. The choice is read from `localStorage`, falling back to the OS `prefers-color-scheme`
setting, and an inline script applies it before the bundle loads so it never flashes light.

---

### 🟣 Tier 5 — Curveballs

**Q54. How does your app measure distance and area on a curved Earth?**
Geodesically, on a sphere. Distance uses the haversine formula; area uses the spherical-excess sum
`|Σ (λᵢ₊₁ − λᵢ)(2 + sin φᵢ + sin φᵢ₊₁)| · R²/2`, both on the WGS 84 mean radius of 6,371,008.8 m.
We checked it against pyproj's true ellipsoidal geodesics: we read **0.12% short on distance and
0.23% long on area**. Both formulas share one radius, so they stay consistent with each other.

**Q55. Why not just use the planar shoelace formula on the latitude/longitude values?**
Because a degree is not a fixed distance. At our latitude of 22.47°N one degree of longitude spans
**102.9 km**, not the 111.3 km it spans at the Equator — a factor of cos φ = 0.924. Treating the
raw degrees as flat x/y over-estimates our station polygon by **+8.7%** (12,771 m² instead of the
true 11,745 m²). You must either work on the sphere, as we do, or reproject to a metric CRS first.

**Q56. What are the limitations of the shapefile format?**
Four big ones: a 2 GB per-file limit; field names capped at 10 characters (which is why we have
`Longititud`); only one geometry type per file; and no support for topology, nulls in numeric
fields, or `Date`+time. It also scatters one dataset across five files.

**Q57. What would you use instead of a shapefile today?**
GeoPackage (`.gpkg`) — a single SQLite file holding multiple layers, long field names, proper
types, and no 2 GB limit. Or GeoJSON for web interchange. Shapefile persists mainly because of
30 years of institutional inertia.

**Q58. How accurate are your coordinates?**
A smartphone GPS is accurate to roughly 3–5 metres under open sky, degrading near buildings due to
multipath error. We recorded 6 decimal places, which is 0.11 m of *precision* — but precision is
not accuracy. Survey-grade accuracy would need differential GPS or RTK.

**Q59. Why record 6 decimals if the GPS is only accurate to metres?**
So no information is lost to rounding. The GPS reports what it reports; truncating to 4 decimals
would add 11 m of error on top of the GPS's own 3–5 m. You record at full precision and state the
accuracy separately.

**Q60. What is multipath error?**
When the satellite signal reflects off a building or surface before reaching the receiver, it
travels further than the direct path, so the receiver computes a slightly longer distance and
misplaces the position. It is worst in narrow spaces between tall structures.

**Q61. Does GPS need mobile internet?**
No. GPS is a receive-only satellite signal — the phone listens to satellites and computes its own
position. Internet only speeds up the initial fix (assisted GPS) and loads the map imagery.

**Q62. What would you do differently next time?**
Three things: fix the `Longititude` spelling in the source CSV before import; declare field widths
explicitly rather than letting QGIS infer 254-character text fields; and take several readings per
point and average them to reduce GPS error.

**Q63. Why does a GeoJSON export drop some fields?**
GeoJSON stores properties as arbitrary JSON, so nothing is *forced* to drop — but exports can be
configured to include only selected fields. Our GeoJSON keeps `Point_ID`, `Point_Name`, `Category`
and `Description`, since the latitude and longitude are already the geometry.

**Q64. If I gave you a shapefile in a different CRS, would your app still work?**
Yes. `lib/crs.ts` reads the `.prj`, checks whether the extent is plausibly in degrees, and
reprojects to WGS 84 explicitly when it is not — because Leaflet only accepts WGS 84 coordinates.

---

## 📎 Appendix A · All 20 Surveyed Points

| ID | Point Name | Latitude | Longitude | Category | Description |
|---:|---|---|---|---|---|
| 1 | Station South-East Corner | 22.471064 | 91.796374 | Rail Line | End of station platform South-East end |
| 2 | Platform North Corner | 22.471145 | 91.796453 | Platform | End of station Platform North |
| 3 | Station Tola | 22.471264 | 91.796356 | Shop | Station Tola Shop |
| 4 | Station North-East Corner | 22.471326 | 91.796238 | Station Road | End of Station North-East corner |
| 5 | Station North 1 | 22.471222 | 91.795904 | Station Road | End of station North Corner 1 |
| 6 | Station North Entrance | 22.470944 | 91.794525 | Entrance | Main Entrance |
| 7 | Mosque | 22.470877 | 91.793961 | Mosque | Station Mosque |
| 8 | Police Box | 22.470919 | 91.793653 | Police Box | Station Police Box |
| 9 | Station North-West Entrance | 22.470694 | 91.793622 | Entrance | Station Zero Point Entrance |
| 10 | Station Washroom | 22.470899 | 91.793552 | Washroom | Station Washroom |
| 11 | Station North-West Corner | 22.470806 | 91.793438 | Station Road | Station North-West Corner |
| 12 | Dutch Bangla Booth | 22.470631 | 91.793344 | Bank | Dutch Bangla Bank ATM booth |
| 13 | Station West Entrance | 22.470486 | 91.793498 | Entrance | Station Teachers Club Entrance |
| 14 | Station South-West Corner | 22.470325 | 91.793443 | Station Road | Teachers Club Corner |
| 15 | Platform West Corner | 22.470497 | 91.793679 | Platform | Platform West Corner |
| 16 | Platform Middle | 22.470641 | 91.794561 | Platform | Platform Middle |
| 17 | Station South Entrance | 22.470633 | 91.794825 | Entrance | Station South Campus Bou Bajar Entrance |
| 18 | Kalam Store | 22.470711 | 91.795069 | Shop | Kalam Store Shop |
| 19 | Longor Khana | 22.470766 | 91.795407 | Shop | Longor Khana Shop |
| 20 | Station South Corner | 22.470857 | 91.795855 | South Side | Station South Campus Side Corner |

**Categories used:** Rail Line, Platform (3), Shop (3), Station Road (4), Entrance (4), Mosque,
Police Box, Washroom, Bank, South Side.

---

## 📎 Appendix B · File Inventory

| File | Size | What it is |
|---|---:|---|
| `GIS Lab Task-2 (Group project).pdf` | 269 KB | The assignment brief |
| `GIS_Lab2_Group8_Manual.docx` | 30 KB | Our step-by-step project manual |
| `GIS Station Map - Sheet1.csv` | 1.6 KB | The raw survey — source of truth |
| `GIS Station Map - Sheet1.geojson` | 6.0 KB | GeoJSON export of the survey |
| `Group08_Station.shp` | 660 B | Geometry — 20 points |
| `Group08_Station.shx` | 260 B | Record index |
| `Group08_Station.dbf` | 16.6 KB | Attribute table |
| `Group08_Station.prj` | 145 B | CRS as WKT |
| `Group08_Station.cpg` | 5 B | Encoding (`UTF-8`) |
| `Group08_Station.qmd` | 680 B | QGIS layer metadata sidecar |
| `Group08.qgz` | 18.7 KB | The QGIS project |
| `Group08_Map_Layout.png` | 1.58 MB | Exported map layout |
| `Map.pdf` | 538 KB | Map layout as PDF |
| `Task 02 - Web App/` | — | ShapeView source |

---

## 📎 Appendix C · Glossary

| Term | Meaning |
|---|---|
| **Attribute** | A non-spatial property of a feature — its name, category, description |
| **Basemap** | A background reference map (streets, imagery) drawn under your data |
| **Bounding box / Extent** | The rectangle enclosing all features: min X, min Y, max X, max Y |
| **CRS** | Coordinate Reference System — how numbers map to positions on Earth |
| **Datum** | The model of the Earth's shape and its positioning (e.g. WGS 84) |
| **dBASE / DBF** | The 1980s database format shapefiles use for attributes; fixed-width records |
| **Digitising** | Creating vector features by drawing them, usually over a reference image |
| **EPSG** | A registry of coordinate systems; EPSG:4326 = WGS 84 geographic |
| **Feature** | One geographic object — one geometry plus its attribute row |
| **GeoJSON** | A JSON format for geographic features; what web maps consume |
| **Geographic CRS** | Coordinates in angular units (degrees) on an ellipsoid — unprojected |
| **Graticule** | The grid of latitude and longitude lines drawn on a map |
| **Layer** | One dataset displayed on the map; layers stack like transparent sheets |
| **Multipath error** | GPS error from signals reflecting off surfaces before reaching the receiver |
| **Print Layout** | QGIS's page designer for producing a printable map |
| **Projected CRS** | Coordinates flattened onto a plane, usually in metres |
| **Projection** | The mathematics of flattening a curved Earth onto a flat map |
| **Raster** | Grid-of-cells data — imagery, elevation |
| **Symbology** | The visual style of a layer — colour, size, shape |
| **Vector** | Discrete coordinate-based features — points, lines, polygons |
| **Web Mercator** | EPSG:3857, the conformal projection used by nearly all web tile services |
| **WGS 84** | World Geodetic System 1984 — the global GPS datum |
| **WKT** | Well-Known Text — the text encoding of a CRS definition found in `.prj` |

---

<div align="center">

**Group 08** · CSE 618 — Geographic Information System Lab
University of Chittagong

*Good luck. 🍀*

</div>

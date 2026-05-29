# Power BI Activity — BrewPoint Café Sales Dashboard (Start to Finish)

A hands-on practice activity for **Power BI Desktop (free)**, version
**2.154.x (May 2026 build)**. It mirrors the Day 11 multi-table report, but with a
**new story, four data tables, and a complete dashboard**.

> **Beginner-friendly note (read me first):** This guide assumes **no prior Power BI
> experience**. Work through the sections **in order, top to bottom**, and build
> **one thing at a time** — one measure, then the next; one visual, then the next.
> There is no "do it all at once" button, and that's normal. If a word is new, just
> keep following the clicks — every step tells you exactly what to press. You can't
> really break anything; save often (Ctrl+S) and you're safe.

> Menu and pane names match this Power BI version. If a label on your screen looks a
> little different, the closest match is given in *(italics in parentheses)*.

---

## The scenario

**BrewPoint Café** is a Philippine coffee-shop chain with 8 branches. Management
wants a one-page **Sales Performance Dashboard** for 2025 that answers:

- How much did we sell, and how many orders did we serve?
- Which **regions** and **branches** earn the most?
- How do sales **trend month by month**?
- Which **product categories** drive revenue?
- Who are our **top-performing staff**?
- **Where** are our branches, on a map?

You are the data analyst. Build it in Power BI.

---

## What you will build

One report page (a **dashboard**) containing:

- **6 KPI cards**: Total Sales, Total Orders, Units Sold, Average Order Value,
  NCR Sales, Coffee Sales.
- **6 visuals**: a bar chart, a line chart, a donut chart, a treemap, a column
  chart, and a map.
- **6 DAX measures** powering them.
- **3 relationships** connecting the four tables (a **star schema**).

All money is shown in Philippine pesos (₱).

---

## The data (4 files)

Keep all four CSV files together in one folder:

`Cafe_branches.csv`, `Cafe_products.csv`, `Cafe_staff.csv`, `Cafe_orders.csv`

### Data dictionary

**`Cafe_orders.csv`** — the **fact** table (one row = one order, 180 rows):

| Column | Meaning | Type |
|--------|---------|------|
| order_id | unique order number | Whole number |
| order_date | date of the order (2025) | Date |
| branch_id | which branch (links to branches) | Text |
| product_id | which product (links to products) | Text |
| staff_id | who served it (links to staff) | Text |
| quantity | units sold in that order | Whole number |
| total | peso amount of that order | Whole number |

**`Cafe_branches.csv`** — branch list (8 rows):

| Column | Meaning | Type |
|--------|---------|------|
| branch_id | branch code (e.g. B01) | Text |
| branch_name | branch name | Text |
| city | city | Text |
| region | region (NCR, Central Visayas, …) | Text |
| latitude | map coordinate | Decimal number |
| longitude | map coordinate | Decimal number |
| opened_date | when the branch opened | Date |

**`Cafe_products.csv`** — menu (15 rows): `product_id`, `product_name`,
`category` (Coffee, Non-Coffee, Tea, Pastry, Snack), `price`.

**`Cafe_staff.csv`** — employees (12 rows): `staff_id`, `staff_name`, `role`,
`gender`, `hire_date`.

> **Why coordinates are included:** `branches` already has `latitude`/`longitude`,
> so the map plots reliably without Power BI guessing locations from city names.

---

## 0. Power BI Desktop layout (orientation)

- **The ribbon** (top) — tabs: *Home, Insert, Modeling, View, Optimize, Help*. Extra
  tabs appear when you select something: **Table tools** / **Column tools** (table or
  column selected) and **Measure tools** (measure selected).
- **The left view switcher** (icons on the far left), top to bottom:
  - **Report view** — where you place visuals.
  - **Table view** — view/clean the loaded data. *(Older versions: "Data view".)*
  - **Model view** — build relationships.
- **The right side** has three panes: **Filters**, **Visualizations**, and **Data**.
  *(The **Data** pane was called **Fields** in older versions.)*

---

## 1. Import the four CSV files

1. **Home** ribbon → **Get data ▾ → Text/CSV**.
   *(If hidden: **Get data → More… → Text/CSV**.)*
2. Pick **`Cafe_orders.csv`** → **Open** → in the preview window click **Load**.
3. Repeat for **`Cafe_branches.csv`**, **`Cafe_products.csv`**, **`Cafe_staff.csv`**.
4. In the **Data** pane you should now see four tables: **orders**, **branches**,
   **products**, **staff**.

> **Best practice — keep your files in a stable folder.** If you move the CSVs later,
> Power BI loses them and you must repoint the source
> (**Home → Transform data → Data source settings**).

---

## 2. Check data types and add a "MonthStart" column

### 2a. Verify data types
1. Click **Table view** (left rail), select each table, click a column, and read
   **Column tools → Data type**. Make sure:
   - `order_id`, `quantity`, `total`, `price` = **Whole number**
   - `latitude`, `longitude` = **Decimal number**
   - `order_date`, `opened_date`, `hire_date` = **Date**
   - everything else (ids, names, region, city, category, role, gender) = **Text**
2. Fix any wrong type from the **Data type** dropdown.

### 2b. Add a MonthStart column (for the monthly line chart)
1. **Home → Transform data** (opens **Power Query Editor**).
2. In the **Queries** list, click **orders**.
3. Click the **`order_date`** column.
4. **Add Column** ribbon → **Date ▾ → Month ▾ → Start of Month**.
5. Double-click the new column header and rename it **`MonthStart`**.
6. **Home → Close & Apply**.

> **Why?** It lets the line chart show one clean point per **month** (12 points)
> instead of one per day.

---

## 3. Build the relationships (Model view)

1. Click **Model view**. You'll see four table boxes.
2. Power BI usually auto-detects the links. Confirm **three** lines exist:
   - `orders[branch_id]` → `branches[branch_id]`
   - `orders[product_id]` → `products[product_id]`
   - `orders[staff_id]` → `staff[staff_id]`
3. If a line is missing, **drag** the field from `orders` onto the matching field in
   the other table.
4. Double-click each line and confirm: **Cardinality = Many to one (\*:1)**,
   **Cross-filter direction = Single**, **Active = ✔**.

This is a **star schema**: `orders` (the fact, in the middle) connected to three
**dimension** tables (`branches`, `products`, `staff`).

> **For the submission:** take a **screenshot of this Model View**, then (in Report
> view) add a **second page** named **`Data Model`** and paste the screenshot there
> (**Insert → Image**, or Ctrl+V).

> **Best practice:** relate tables on **ID keys**, keep cross-filter **Single**, and
> in Report view **hide** the key columns in `orders` (`branch_id`, `product_id`,
> `staff_id`) — right-click → **Hide**. Users slice by region/category/staff, not by
> raw codes.

---

## 4. Create the six DAX measures

> **What's a measure?** A reusable calculation (like an Excel formula) that
> recalculates automatically based on what a visual shows. You make them **one at a
> time** — there is no "create all six" button, so you'll repeat the same short loop
> six times. Go slowly; it's the same steps each time.

**The loop — repeat once per measure (6 times total):**

1. In the **Data** pane, **right-click the `orders` table → New measure**. A
   **formula bar** appears under the ribbon.
2. **Delete** anything in the bar.
3. **Type or paste one** formula below. Include the part **before the `=`** — that
   becomes the measure's name.
4. Press **Enter**. The measure appears under `orders` with a **Σ / calculator** icon.
5. Format it (see "Formatting as pesos" below), then go **back to step 1** for the
   next one.

| # | Measure name | Formula | Format |
|---|--------------|---------|--------|
| 1 | **Total Sales** | `Total Sales = SUM(orders[total])` | ₱, 0 decimals |
| 2 | **Total Orders** | `Total Orders = COUNTROWS(orders)` | Whole number |
| 3 | **Units Sold** | `Units Sold = SUM(orders[quantity])` | Whole number |
| 4 | **Average Order Value** | `Average Order Value = ROUND(AVERAGE(orders[total]), 0)` | ₱, 0 decimals |
| 5 | **NCR Sales** | `NCR Sales = CALCULATE([Total Sales], branches[region] = "NCR")` | ₱, 0 decimals |
| 6 | **Coffee Sales** | `Coffee Sales = CALCULATE([Total Sales], products[category] = "Coffee")` | ₱, 0 decimals |

> Measures 5 and 6 reuse `[Total Sales]` inside **CALCULATE** — write the base once,
> reuse it everywhere. Change the base later and both update automatically.

### Formatting a measure as pesos (₱)
Select the measure, then on the **Measure tools** ribbon:
- **Easy way:** click the currency button (**$ ▾**) → pick the **Philippine peso (₱)**
  entry (type *Philippines* to filter) → click **decrease decimals** until it shows
  **0**. *(For Total Orders / Units Sold, set **Format = Whole number** instead.)*
- **Exact way:** set **Format = Custom**, then type the **Format string**: `"₱"#,##0`

---

## 5. Build the six visuals

Switch to **Report view**. For every visual: click an **empty area** of the canvas,
click the visual's icon in the **Visualizations** pane, then drag fields into the
**field wells** (the boxes on the **Build visual** sub-tab).

> **Tip — which visual is which?** Click a visual; the matching icon in the gallery
> gets a **highlighted border**. Hover it to see the name.

### Visual 1 — Bar chart: Sales by Region
> **Shows:** which **regions** earn the most (ranking).
- Visual: **Clustered bar chart**
- **Y-axis** = `branches[region]`
- **X-axis** = `[Total Sales]`
- *(Best practice)* **… (More options) → Sort axis → Total Sales → Descending**.

### Visual 2 — Line chart: Monthly Sales
> **Shows:** the **trend over 2025** — growth, dips, seasonality.
- Visual: **Line chart**
- **X-axis** = `orders[MonthStart]`
- **Y-axis** = `[Total Sales]`
> If the X-axis shows a date hierarchy (Year/Quarter/Month/Day), click the field's
> dropdown in the X-axis well and pick the plain **`MonthStart`** field.

### Visual 3 — Donut chart: Sales by Category
> **Shows:** each product **category's share** of sales.
- Visual: **Donut chart**
- **Legend** = `products[category]`
- **Values** = `[Total Sales]`

### Visual 4 — Treemap: Sales by Branch
> **Shows:** which **branches** sell the most, biggest blocks first.
- Visual: **Treemap**
- **Category** = `branches[branch_name]`
- **Values** = `[Total Sales]`

### Visual 5 — Column chart: Top Staff by Sales
> **Shows:** your **best-performing staff** (uses the staff table).
- Visual: **Clustered column chart**
- **X-axis** = `staff[staff_name]`
- **Y-axis** = `[Total Sales]`
- *(Best practice)* sort **Descending** so the top performer is first.

### Visual 6 — Map: Branches by City
> **Shows:** *where* each branch is, with bubble size = how much it sells.

**6a. Enable map visuals (one time, needs a restart)**
1. **File → Options and settings → Options → Global → Security**.
2. Tick **✔ Use Map and Filled Map visuals** → **OK**.
3. **Fully close Power BI Desktop** (all windows; check Task Manager that no
   *PBIDesktop.exe* remains) and reopen — otherwise you get **`MapVisualNotEnabled`**.

**6b. Tag the coordinates as geographic**
- Select **`latitude`** (in `branches`) → **Column tools → Data category → Latitude**.
- Select **`longitude`** → **Column tools → Data category → Longitude**.

**6c. Build the map**
- Visual: **Map** *(the bubble map)*
- **Location** = `branches[city]`
- **Latitude** = `latitude` → its dropdown → **Average**
- **Longitude** = `longitude` → its dropdown → **Average**
- **Bubble size** = `[Total Sales]`

> **Why Average?** Each branch/city has one fixed coordinate, so "Average" returns
> that same point. **Rule:** *with* a Location → set Latitude/Longitude to **Average**;
> *without* a Location → set them to **Don't summarize**.

---

## 6. Add the six KPI cards

> KPI cards put the headline numbers across the top so the page reads like a
> dashboard. Make one card per measure.

For each card:
1. Click an **empty area** of the canvas.
2. **Visualizations** pane → click the **Card** icon.
3. **Data** pane → expand **`orders`** → **tick the measure** for this card.
4. Line the cards up in a row across the top.

Make six cards: **Total Sales**, **Total Orders**, **Units Sold**,
**Average Order Value**, **NCR Sales**, **Coffee Sales**.

> The Format pane stays empty ("Add data to your visual to start formatting") until a
> card has a measure. Add the measure first, then format.

### Give each card a title
There are two Card versions; check yours by hovering the highlighted gallery icon
(or by the Format-pane sections):
- **Classic Card** (sections *Callout value*, *Category label*): **General** tab →
  **Title** → **On** → type the label.
- **Newer Card** (sections *Callout*, *Cards*, *Multi-card layout*): **Visual** tab →
  **Callout** → set **Label** to **On** (it shows the measure name as the title).

> You don't need to set ₱ or decimals on the card — that already comes from the
> measure format (§4).

---

## 7. Titles, page header, and polish

> **Best practice — theme once, then align.** **View → Themes** to set one color
> palette. Select visuals with Ctrl+click → **Format → Align / Distribute** to line
> them up. Put the **cards across the top**, charts below. Turn off clutter you don't
> need.

### Chart titles
Select each chart → **paint-roller (Format visual)** → **General → Title → On** →
type a clear name:
- Bar → **Sales by Region (₱)**
- Line → **Monthly Sales (₱)**
- Donut → **Sales by Category**
- Treemap → **Sales by Branch**
- Column → **Top Staff by Sales (₱)**
- Map → **Branches by City**

### Page title (text box)
**Insert → Text box** → type **`BrewPoint Café — Sales Dashboard 2025`** → make it
bold, ~22 pt, dark color → stretch it across the top.

### DAX formulas text box
**Insert → Text box** at the bottom → first line bold **DAX Measures Used**, then:
```
Total Sales = SUM(orders[total])
Total Orders = COUNTROWS(orders)
Units Sold = SUM(orders[quantity])
Average Order Value = ROUND(AVERAGE(orders[total]), 0)
NCR Sales = CALCULATE([Total Sales], branches[region] = "NCR")
Coffee Sales = CALCULATE([Total Sales], products[category] = "Coffee")
```

---

## 8. Save and submit

1. **File → Save as** → choose your folder.
2. **Save as type = Power BI files (\*.pbix)**.
3. Name it **`Cafe_Dashboard_[YourName].pbix`** → **Save**.
4. Upload the `.pbix` to the LMS before the deadline.

---

## Grading rubric (100 points)

| Criterion | Points |
|-----------|--------|
| 4 CSVs imported correctly | 5 |
| 3 relationships built (orders → branches/products/staff) | 10 |
| `Data Model` page with Model View screenshot | 5 |
| 6 measures correct (5 each) | 30 |
| Visual 1 — Bar (Sales by Region), titled | 7 |
| Visual 2 — Line (Monthly Sales), titled | 7 |
| Visual 3 — Donut (Sales by Category), titled | 7 |
| Visual 4 — Treemap (Sales by Branch), titled | 7 |
| Visual 5 — Column (Top Staff), titled | 7 |
| Visual 6 — Map (Branches by City), titled | 7 |
| 6 KPI cards present and labeled | 6 |
| Page title + DAX text box + clean, aligned layout | 2 |
| **Total** | **100** |

---

## Appendix A — Measure quick reference

```DAX
Total Sales         = SUM(orders[total])
Total Orders        = COUNTROWS(orders)
Units Sold          = SUM(orders[quantity])
Average Order Value = ROUND(AVERAGE(orders[total]), 0)
NCR Sales           = CALCULATE([Total Sales], branches[region] = "NCR")
Coffee Sales        = CALCULATE([Total Sales], products[category] = "Coffee")
```

## Appendix B — Field wells cheat sheet

| Visual | Well 1 | Well 2 |
|--------|--------|--------|
| Clustered bar chart | **Y-axis** = region | **X-axis** = Total Sales |
| Line chart | **X-axis** = MonthStart | **Y-axis** = Total Sales |
| Donut chart | **Legend** = category | **Values** = Total Sales |
| Treemap | **Category** = branch_name | **Values** = Total Sales |
| Clustered column chart | **X-axis** = staff_name | **Y-axis** = Total Sales |
| Map | **Location** = city; **Latitude** = latitude *(Average)*, **Longitude** = longitude *(Average)* | **Bubble size** = Total Sales |
| Card | **Fields** = a measure | — |

## Appendix C — Troubleshooting

- **Visuals/cards blank, only titles show** → click **Home → Refresh** to load data.
- **Privacy / data source prompt on refresh** → **Continue / Ignore privacy levels**;
  for file access pick **Anonymous → Connect**. It's only reading local CSVs.
- **Map error `MapVisualNotEnabled`** → enable it in **Options → Global → Security**,
  then **fully restart** Power BI Desktop.
- **Map: "Remove Location to display a latitude/longitude pair…"** → set Latitude and
  Longitude to **Average** (because Location = city is filled).
- **Format pane empty (only a search box)** → the visual has no field; add the measure
  first, then format.
- **Numbers not in pesos** → reselect the measure and reapply the ₱ format (§4).

## Appendix D — Best practices at a glance

- **Model:** one fact + dimensions (star schema); join on ID keys; cross-filter
  Single; hide key columns.
- **DAX:** measures (not calculated columns) for aggregations; write a base measure
  and reuse it; format on the measure.
- **Visuals:** meaningful titles with units; sort bars/columns by value; one theme;
  align everything; cards top-left.
- **Files:** keep CSVs in a stable folder; save early and often.

## Appendix E — Answer key (self-check)

After you build everything, your headline numbers should match these:

| Number | Value |
|--------|-------|
| Total Sales | **₱73,815** |
| Total Orders | **180** |
| Units Sold | **412** |
| Average Order Value | **₱410** |
| NCR Sales | **₱49,095** |
| Coffee Sales | **₱48,560** |

**Sales by Region:** NCR ₱49,095 · Central Visayas ₱8,230 · Davao Region ₱5,670 ·
Western Visayas ₱5,505 · Northern Mindanao ₱5,315

**Sales by Category:** Coffee ₱48,560 · Non-Coffee ₱11,355 · Tea ₱6,240 ·
Pastry ₱5,810 · Snack ₱1,850

**Top branch:** BrewPoint Quezon Ave (₱16,860). **Top staff:** Grace Tan (₱8,230).

If your totals match, your model and measures are correct.

---

*Activity for TESDA Data Analytics Level III · Power BI Desktop 2.154.x (May 2026),
free edition.*

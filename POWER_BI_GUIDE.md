# Manufacturing and Inventory

Open **powerbi/Manufacturing and Inventory.pbix** in Power BI Desktop for the imported data and all nine interactive pages. Extract the [editable project](powerbi/Editable-PBIP.zip) and open Manufacturing and Inventory.pbip alongside the Report and SemanticModel folders.

For a refresh, run the project pipeline first. Set the Folder parameter to the full path of the generated output directory without a trailing slash, then refresh in Desktop. The review ZIP omits the generated database and CSVs. These are only needed for refresh or independent validation.

Inventory balances use the latest snapshot in the selected period. The default close is December 2025. Purchases, supplier deliveries and production span January 2024 through December 2025. Mean attainment averages individual production records. Mean inactivity averages snapshot records, while the age chart sums closing units. The last page limits its metrics to positions requiring replenishment.

## Desktop evidence

[Overview](docs/powerbi/01.jpg) · [Inventory](docs/powerbi/02.jpg) · [ABC and XYZ](docs/powerbi/03.jpg) · [Ageing](docs/powerbi/04.jpg) · [Procurement](docs/powerbi/05.jpg) · [Suppliers](docs/powerbi/06.jpg) · [Production](docs/powerbi/07.jpg) · [Warehouses](docs/powerbi/08.jpg) · [Reordering](docs/powerbi/09.jpg)

Run [ControlQuery.dax](powerbi/ControlQuery.dax) in DAX query view to compare the current model with [65 reference checks](powerbi/Validation.csv). The results cover 59 measures and six warehouse and time controls. Warehouse 3 closes at INR 23,388,121, including INR 6,941,851 of dead stock.

From the repository root, run **python powerbi/validate.py** to compare the saved Desktop row and four grouped exports with output/analysis.db and fixed policy checks. This offline test reads the captured results. To repeat the [group comparisons](powerbi/Groups.csv) in Desktop, substitute speed, abc or xyz for age in the query below. The TSV files store group, units and INR without headers.

~~~dax
EVALUATE
SUMMARIZECOLUMNS(
    FactInventorySnapshot[age],
    "Units", [Total closing],
    "INR", [Total value]
)
~~~

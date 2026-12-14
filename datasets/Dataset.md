## Dataset

The original raw dataset is sourced from Kaggle: [Craigslist Cars+Trucks Data](https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data). Because the full raw dataset is **1.1 GB** which exceeds GitHub's file size limits the original file is not included directly in this repository and can be downloaded via the link above.

To make the data lightweight and reproducible for this repository, the raw dataset was filtered down to the relevant subset of records and limited to the following **20 columns**, saved inside `vehicles_filtered.zip`:

- `id`
- `price`
- `year`
- `manufacturer`
- `model`
- `condition`
- `cylinders`
- `fuel`
- `odometer`
- `title_status`
- `transmission`
- `drive`
- `type`
- `state`
- `region`
- `county`
- `posting_date`
- `seller_type`
- `odometer_broken`
- `odometer_rolled_over`

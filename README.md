# Used Car Price Analysis — Massachusetts

This project analyzes Craigslist used car asking prices in Massachusetts to examine how vehicle characteristics relate to listed prices. It investigates the price premium for AWD/4WD vehicles, the discount for rebuilt or salvage titles on cars under 10 years old, how fast luxury brands (BMW, Audi, and Mercedes-Benz) depreciate with age compared with mass-market brands (such as Toyota, Honda, Ford, Chevrolet, and Nissan), and how asking prices change per 10,000 miles across mileage brackets.

Using cleaned Massachusetts listings (3,789 listings from a 2026 Craigslist snapshot), the project combines log-linear regression with bootstrap confidence intervals and a Random Forest model to estimate percentage differences and predict asking prices. Because Craigslist prices reflect seller asking prices rather than final sale prices, results describe listed market values rather than completed transactions.

## Dataset

The original raw dataset is sourced from Kaggle: [Craigslist Cars+Trucks Data](https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data). Because the full raw dataset is **1.1 GB**—which exceeds GitHub's file size limits—the original file is not included directly in this repository and can be downloaded via the link above.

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

## Research Questions

- **AWD/4WD price premium:** How much higher are asking prices for AWD/4WD vehicles than for FWD/RWD vehicles in Massachusetts after accounting for other vehicle features[cite: 2]?
- **Rebuilt/salvage title discount:** What percentage discount do sellers offer for vehicles with a rebuilt or salvage title compared with clean-title vehicles among cars under 10 years old[cite: 2]?
- **Luxury vs. mass-market depreciation:** Between 5 and 15 years of age, which of BMW, Audi, and Mercedes-Benz shows the slowest decline in asking price per year of age, and how does that compare with mass-market brands in Massachusetts listings[cite: 2]?
- **Mileage depreciation:** How much asking value does a used car in Massachusetts lose for every 10,000 miles added to its odometer, and how does this rate vary across mileage brackets (under 50k, 50k–100k, and over 100k miles)[cite: 2]?

## Methodology

- **Log-linear regression with bootstrap intervals:** Ordinary least squares regression on $\ln(\text{price})$ converts coefficients into percentage price differences ($\exp(\beta) - 1$) across sequential control specifications, paired with bootstrap resampling to estimate uncertainty[cite: 2].
- **Mileage brackets and Random Forest:** Linear regression with mileage bracket variables is compared against a `RandomForestRegressor` (`scikit-learn`) to capture nonlinear relationships without relying solely on fixed brackets[cite: 2].
- **Model evaluation:** Models are evaluated using 5-fold cross-validation and a held-out test set, measuring prediction error in dollars via **RMSE** and explained variance via **$R^2$**[cite: 2].

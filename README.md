# Used-Car-Price-Prediction-Massachussetts

This project analyzes Craigslist used car listings in Massachusetts to identify the factors that drive asking prices. It measures the price premium for AWD/4WD, the discount for rebuilt or salvage titles, how fast luxury brands (BMW, Audi, Mercedes-Benz) lose value with age compared to mass-market brands, and how much value a car loses per 10,000 miles. It then builds regression models to predict prices and estimate how much each vehicle feature is associated with price differences.  


Dataset link:

https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data

Questions to resolve:

* How much higher are asking prices for AWD/4WD vehicles than for FWD/RWD vehicles in Massachusetts? 

* What percentage discount do sellers have to offer for vehicles with a rebuilt or salvage title compared to a clean title for cars that are under 10 years old? 

* Between 5 and 15 years of age, which of BMW, Audi, and Mercedes-Benz shows the slowest decline in asking price per year of age, and how does that compare with mass-market brands (e.g., Toyota, Honda, Ford, Chevrolet, Nissan) in Massachusetts listings? 

* How much resale value does a used car in Massachusetts lose for every 10,000 miles added to its odometer, and how does this depreciation rate vary across different mileage brackets (e.g. under 50k, 50k–100k, and over 100k)?


Question 4 needs quantitative analysis, since it asks how much value a car loses per 10,000 miles. 

I will use Linear Regression on log(price) because its coefficients directly give the percentage loss per 10,000 miles across mileage brackets, and a Random Forest Regressor (scikit-learn) to check whether a nonlinear model predicts prices more accurately. 

Both will be evaluated on a held-out test set using RMSE (average prediction error in dollars) and R² (percentage of price variation explained). 

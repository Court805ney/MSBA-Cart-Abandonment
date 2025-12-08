# MSBA-Cart-Abandonment
MyCoke360 Cart Abandonment Individual Section

## Table of Contents
- [Business Problem and Project Objective](#business-problem-and-project-objective)
- [Group Solution](#group-solution)
- [Individual Contribution](#individual-contribution)
- [Difficulties Encountered](#diffifulties-encountered)
- [What I learned](#what-i-learned)
- [Notebooks and Source Code](#notebooks-and-source-code)

## Business Problem and Project Objective
Swire has launced an ordering website for customers called MyCoke360 but a challenge that they have had with this platform is that customers add items to their cart but do not finish the checkout process which causes their cart to be adandoned. This leads to a loss of revenue, inefficient forecasting, and inefficient delivery planning. The objective of this project was to analyze key characteristics of the cause of an abandoned cart and recommend strategies to recover those carts to improve the amount of successful orders on the site.

## Group Solution
First our group cleaned the raw data and combined Google Analytic event data with all other datasets such as sales, customer, material, and order. We then defined an abandoned cart as a customer that adds an item to their cart but does not make an order with in their order window, if a customer did not add an item within the order window the data was dropped as we neither considered it abandoned nor succesfull. Next, we build a classification model to predict the probability of cart abandonment at the order window level in order to analyse the different characteristics that associated with the different probabilities. We then used our model outputs to identify customer and package characteristics of high risk abandonment. From there we used simulations to see if interventions such as email reminders, text messages, and phone calls would improvement cart abandonment. Success from these simulations were tracked based on the increase of successful checkouts and decrease of abandonded carts with in each order window where an item was added. 

## Individual Contribution
My contribution focused on SKU level high-risk identification. I first standardized MATERIAL_ID fiels, annd expanded JSON product arrays into individual records so that I could merge material attributes to enable SKU-level risk scoring. I then calculated the risk index for each package type, brand, and category which was done from a simple equation of abandoned percentage minus successful percentage. I then trained a simple decision tree model to validate that SKU attributed have predictive power over successful/abandoned orders. From here we could offere strategic recommendations based off finding such as a deeper look into how certain packages are represented on the platform and the order in which they pop up within a search.

## Difficulties Encountered
The dataset we received was very large making it hard to use the full data so we made the decision to take a random sample when running analysis. Another part was that the data was skewed toward a limited number of brrands and categories which made certain insights not as meaningful. There was also a higher percentage of successful orders than abandoned carts so our training models had better predictive power when finding traits of a successdul order, although the reason we settled on the skewed data was that companies generally want to have more successful orders and this imbalance is more realistic to what they would see.

## What I learned
I became better at taking large data sets and cleaning and formatting it to be useable for modeling. I also learned how to build a simple machine learning model to use in a simulation to predict how an intervention would perform on random data. I also learned that really understanding the business is the first key step to any analysis/modeling. There were many different ways to go about this project some which would be non-impactful for the business even if they gave some interesting insights. Knowing limitation the company has when making changes is also extremely important.

## Notebooks and Source Code
-[High Risk Package Analysis](high_risk_packages.py)

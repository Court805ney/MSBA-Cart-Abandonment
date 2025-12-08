# MSBA-Cart-Abandonment
MyCoke360 Cart Abandonment Individual Section

## Table of Contents
- [High Risk Package Identification](#high-risk-package-identification)
- [Abandoned Risk Index](#abandoned-risk-index)
- [Key Insights](#key-insights)
- [Predictive Modeling](#predictive-modeling)
- [Strategic Recommendation](#strategic-recommendation)
- [Notebooks and Source Code](#notebooks-and-source-code)

## High Risk Package Identification
This part of the project focused on understanding how product-level attributes such as pack type, brand, and beverage category influence cart abandonment. In order to run this analysis I first put together a product-leve database but:
  1. Normalizing MATERIAL_ID fields in the google analytics data from item arrays
  2. Expanded the JSON items into on record per SKU by customer order window
  3. Joined with the product data table to add Pack type, brand, and beverage category for each SKU

## Abandoned Risk Index
For each of the three attributes of pack type, brand, and beverage category I calculated an abandoned risk score: Risk = %abandoned - %successful orders

From the above calculation a positive risk score would mean the SKU attribute is over-represented in abandoned carts relative to succeddful orders. A negative risk score would mean that the product in more prevelent in successful orders, making it a strong SKU for selling.

## Key Insights
High Risk Pack Type
1. Bag-in-Box: Risk score +13.6. This was the package type that was most prevelent in abandoned carts. There can be multiple reasons why many customers are not completing their orders once adding Bag-in-Box into their cart and the initial suggestions would be to make sure that there is a clear and updated image for this package and secondly would be to make sure that there is not an issue with a pricing error on the MyCoke360 app.
2. Plastic Bottle - Contour: Risk score +4.45. This package was the second highest risk index for abandoned carts, although significantly lower that BIB, it is good to evaluate how this package is represented on the app as well.

Low Risk Pack Type
1. Plastic Bottle - Other: Risk score -13.68. This package type is typically seen in successful orders. Some investigations to look into would be is this just a more common package for customers to order or is this package represented on the MyCoke360 app in a different way than the high risk packages.

When reviewing brands, the analysis showed that Oliver Originals had the highest risk score (+11.36), meaning customers frquently selected these items but did not complete checkout. All other brands were more evenly distributed between abandoned and successful orders. Because the dataset was dominated by two brands (Fiss Factory and Oliver Originals), the brand-level rish insight should be interpreted with caution. The same pattern existed at the category level: core sparkling and energy drinks were the two dominant categories, making it harder to determine broader category-level rish patterns from the current data

## Predictive Modeling
To validate that product attribuites have predictive power over cart abandonment, I trained an interpretable decision tree model using the three above features. The model achieved 79% accuracy on the test set, with a string recall for successful orders at .91 but a weaker recall for abandoned carts at .40, which is due to having skewed data with higher predictive power of successful carts. Feature importance from the decision tree show that unknown brands are the strongest predictor for cart abandonement. Investigating why there are unknown brands in the system would be a first fix. On the other hans we can see that glass bottles and aluminum cans will most likely lead to a successful order. 

## Strategic Recommendation
A targeted cart recovery program:
1. Trigger outreach for carts containing high-risk SKUs or brands
2. Clarify and fix all unknown pack cat, brand, and categories
3. Try bundling promotions to mix packages that have a high risk for abandonment with high succesfull order ones

## Notebooks and Source Code
-[High Risk Package Analysis](high_risk_packages.py)

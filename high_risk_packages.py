
"""
Created on Tue Oct 28 17:28:26 2025

@author: courtneyyoshimoto
"""

import pandas as pd
import json


#load data from cass files
ga = pd.read_csv("/Users/courtneyyoshimoto/Downloads/IS 6813 Final Output for Modeling.csv")
material = pd.read_csv("/Users/courtneyyoshimoto/Downloads/material.csv")

#normalize the materila ids
def pad18(x):
    return pd.Series(x, dtype="string") \
             .str.replace(r"\.0$", "", regex=True) \
             .str.replace(r"[^0-9]", "", regex=True) \
             .str.zfill(18)

#get rows with explicit MATERIAL_ID
ga_direct = ga.loc[ga["MATERIAL_ID"].notna(), ["CUSTOMER_ID","made_a_purchase","MATERIAL_ID","ORDER_QUANTITY"]].copy()
ga_direct["MATERIAL_ID"] = pad18(ga_direct["MATERIAL_ID"])
ga_direct["QTY"] = pd.to_numeric(ga_direct["ORDER_QUANTITY"], errors="coerce").fillna(1)

#parse the items
def parse_items(s):
    try:
        if pd.isna(s) or s == "[]": 
            return []
        obj = json.loads(s)
        out = []
        for d in obj:
            iid = str(d.get("item_id", "")).strip()
            qty = pd.to_numeric(d.get("quantity", 1), errors="coerce")
            out.append({"MATERIAL_ID": iid, "QTY": 1 if pd.isna(qty) else int(qty)})
        return out
    except Exception:
        return []

ga_items = ga.loc[ga["ITEMS"].notna(), ["CUSTOMER_ID","made_a_purchase","ITEMS"]].copy()
ga_items["parsed"] = ga_items["ITEMS"].apply(parse_items)
ga_items = ga_items.explode("parsed").dropna(subset=["parsed"])
ga_items["MATERIAL_ID"] = ga_items["parsed"].apply(lambda d: d["MATERIAL_ID"])
ga_items["QTY"] = ga_items["parsed"].apply(lambda d: d["QTY"])
ga_items = ga_items.drop(columns=["parsed","ITEMS"])
ga_items["MATERIAL_ID"] = pad18(ga_items["MATERIAL_ID"])

#merge with materials to get attributes
ga_long = pd.concat(
    [ga_direct[["CUSTOMER_ID","made_a_purchase","MATERIAL_ID","QTY"]],
     ga_items[["CUSTOMER_ID","made_a_purchase","MATERIAL_ID","QTY"]]],
    ignore_index=True
)

material["MATERIAL_ID"] = pad18(material["MATERIAL_ID"])
attrs = ["PACK_TYPE_DESC","TRADE_MARK_DESC","BEV_CAT_DESC"]
ga_attr = ga_long.merge(material[["MATERIAL_ID"] + attrs], on="MATERIAL_ID", how="left")
ga_attr[attrs] = ga_attr[attrs].fillna("Unknown")

#identifying that 1 = successful, 0 = abandoned
ga_attr["ORDER_STATUS"] = ga_attr["made_a_purchase"].map({1:"Successful Order", 0:"Abandoned Cart"}).fillna("Abandoned Cart")
ga_attr["y"] = (ga_attr["ORDER_STATUS"] == "Successful Order").astype(int)

#count of each material id by customer order window
def summarize(df, dim):
    df_unique = df[[dim,"ORDER_STATUS","MATERIAL_ID"]].drop_duplicates()
    g = (df_unique.groupby([dim,"ORDER_STATUS"], dropna=False)
                   .size()
                   .unstack(fill_value=0)
                   .reset_index())
    if "Abandoned Cart" not in g.columns: g["Abandoned Cart"] = 0
    if "Successful Order" not in g.columns: g["Successful Order"] = 0
    g["Abandoned %"]  = (g["Abandoned Cart"]  / g["Abandoned Cart"].sum() * 100).round(2)
    g["Successful %"] = (g["Successful Order"] / g["Successful Order"].sum() * 100).round(2)
    g["Risk"] = (g["Abandoned %"] - g["Successful %"]).round(2)
    return g[[dim,"Abandoned Cart","Successful Order","Abandoned %","Successful %","Risk"]] \
             .sort_values("Risk", ascending=False)


#printe reseults
print("\nTop High-Risk PACK TYPES")
print(summarize(ga_attr, "PACK_TYPE_DESC").head(15))

print("\n op High-Risk BRANDS")
print(summarize(ga_attr, "TRADE_MARK_DESC").head(15))

print("\nTop High-Risk CATEGORIES")
print(summarize(ga_attr, "BEV_CAT_DESC").head(15))


#modeling libraries
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt

#define the target and features
features = ["PACK_TYPE_DESC", "TRADE_MARK_DESC", "BEV_CAT_DESC"]
X = ga_attr[features]
y = ga_attr["y"]

#one-hot encode categorical predictors
encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
X_encoded = pd.DataFrame(
    encoder.fit_transform(X),
    columns=encoder.get_feature_names_out(features)
)

#train/ test 70/30 split
X_train, X_test, y_train, y_test = train_test_split(
    X_encoded, y, test_size=0.3, random_state=42, stratify=y
)

#train model using decision tress
tree = DecisionTreeClassifier(max_depth=4, min_samples_leaf=50, random_state=42)
tree.fit(X_train, y_train)

#evaluate model
y_pred = tree.predict(X_test)
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Abandoned (0)","Successful (1)"]))

#print visual
plt.figure(figsize=(18,8))
plot_tree(
    tree,
    feature_names=encoder.get_feature_names_out(features),
    class_names=["Abandoned","Successful"],
    filled=True,
    fontsize=8
)
plt.show()

#print predictor of success
importances = pd.Series(tree.feature_importances_, index=encoder.get_feature_names_out(features))
print("\nTop Predictors of Success:")
print(importances.sort_values(ascending=False).head(10))
import csv
import pandas as pd

#LOAD INATURALIST DATASET
file_path = "occurrence.txt"
df = pd.read_csv(
    file_path,
    sep="\t",
    low_memory=False,
    quoting=csv.QUOTE_NONE,
    on_bad_lines="skip"
)

print(df.shape)
print(df.columns[:30])
df.head()

#KEEP RELEVANT FEATURES
keep_cols = [
    "gbifID", "scientificName", "taxonRank", "kingdom", "phylum", "class", "order",
    "family", "genus", "eventDate", "decimalLatitude", "decimalLongitude",
    "coordinateUncertaintyInMeters", "basisOfRecord",
]

df_subset=df[keep_cols]
print(df_subset.head())

#CLEAN AND FILTER
df_clean=df_subset.dropna(
    subset=["decimalLatitude", "decimalLongitude"]
)#drops missing coordinates

df_clean=df_clean[
    df_clean["basisOfRecord"].isin(
    ["HUMAN_OBSERVATION", "MACHINE_OBSERVATION", "OBSERVATION"]
    )]#filters to only living specimen observations

df_clean=df_clean[
    df_clean["taxonRank"]=="SPECIES"] #filters to only include species level observations

df_clean=df_clean[
    (df_clean["coordinateUncertaintyInMeters"].isna())|
    (df_clean["coordinateUncertaintyInMeters"] <= 1000)] #limit to only 1km of uncertainty

df_clean["eventDate"]=pd.to_datetime(df_clean["eventDate"], errors="coerce")
df_clean=df_clean.dropna(subset=["eventDate"]) #standardises dates

df_clean=df_clean.drop_duplicates(
    subset=["scientificName", "decimalLatitude", "decimalLongitude", "eventDate"]
) #remove duplicates

df_clean[
    "scientificName"]=df_clean["scientificName"
].str.replace(r"(^\w+\s+\w+).*", r"\1", regex=True) #standardise scientific names to binomial

df_clean=df_clean.drop(columns=["basisOfRecord", "taxonRank"]) #drop irrelevant columns

df_clean.to_csv("iNaturalist_Cleaned.csv", index=False)
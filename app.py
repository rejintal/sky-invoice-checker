import streamlit as st
import pandas as pd

st.title("Freight Invoice Checker (Prototype)")
st.write("A simple tool to compare carrier invoices against rate confirmations and flag mismatches.")

# Load sample data
rates = pd.read_csv("rate_confirmations.csv")
invoices = pd.read_csv("carrier_invoices.csv")

# Optional: let user upload their own CSVs
st.sidebar.write("Optional: Upload your own files")
rate_file = st.sidebar.file_uploader("Rate Confirmations CSV", type="csv")
inv_file = st.sidebar.file_uploader("Carrier Invoices CSV", type="csv")

if rate_file and inv_file:
    rates = pd.read_csv(rate_file)
    invoices = pd.read_csv(inv_file)

# Combine both tables by load_id
merged = pd.merge(invoices, rates, on="load_id", how="left")

# Simple check for issues
def check_invoice(row):
    if pd.isna(row["expected_amount"]):
        return "Missing Load ID"
    if row["billed_amount"] != row["expected_amount"]:
        return "Price Mismatch"
    if row["billed_miles"] != row["expected_miles"]:
        return "Mileage Mismatch"
    return "OK"

merged["status"] = merged.apply(check_invoice, axis=1)

# Show results
st.subheader("Audit Results")
flagged = merged[merged["status"] != "OK"]
st.write(f"Checked **{len(merged)}** invoices and found **{len(flagged)}** with issues.")

st.dataframe(flagged)

# Download flagged list
csv = flagged.to_csv(index=False).encode("utf-8")
st.download_button("Download Flagged CSV", csv, "flagged_invoices.csv", "text/csv")

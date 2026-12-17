# Freight Invoice Checker (Prototype)

## The Problem
Small transport teams often compare carrier invoices against rate confirmations manually in spreadsheets. That takes hours and makes it easy to miss billing mistakes like wrong prices, extra mileage, or unknown load IDs.

## The Idea (Track: AUTOMATE)
Drawing on my experience building automated data-validation scripts, I wanted to create a simple, browser-based prototype that loads both CSV files, matches them by `load_id`, and quickly flags any invoices that need a second look.

## The Implementation
- Built with **Python** and **Pandas** for matching and validating the two datasets, and **Streamlit** for a lightweight web UI.
- Used AI to help scaffold the UI boilerplate faster so I could focus on the validation logic and clarity.
- Includes small sample CSV files so anyone can test the app right away without uploading files.

## The Result
- **What worked:** The app successfully flags missing load IDs, price mismatches, and mileage mismatches, and lets the user download the flagged rows as a CSV exception report.
- **Limitations:** As a 2-day prototype, it does not yet catch duplicate load IDs, expects exact CSV column names, and does not parse PDF invoices.

## What I Learned & Next Steps
- **Learned:** Wrapping a basic Python validation script in Streamlit makes it much easier for non-technical operations teams to actually use it.
- **Next steps:** If I had more time, I would add duplicate invoice detection, flexible column mapping for different carrier templates, and basic PDF invoice extraction.

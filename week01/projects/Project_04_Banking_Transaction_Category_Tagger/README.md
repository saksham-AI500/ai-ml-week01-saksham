# Banking Transaction Category Tagger

## Features
- **Data Engineering**: Case-insensitive substring matching and normalization for transaction descriptions.
- **Data Science**: Spending breakdown visualizations (pie chart) and top 5 merchant volume analysis.
- **Application Backend**: Rules are stored externally in `categories.json` to allow business users to update categories without modifying Python code.
- **Bonus**: RapidFuzz implementation to catch typos (e.g., 'AMZON').
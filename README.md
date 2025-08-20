# Hotel Data Analysis Project

A comprehensive data analysis project that explores hotel listing data across major U.S. cities, generating insights about pricing, ratings, and amenities to improve user search experiences.

## 🎯 Project Overview

This project analyzes hotel data to understand:
- **Pricing patterns** across different cities
- **Relationship between price and ratings**
- **Impact of room types** on pricing and reviews
- **Effect of amenities** on hotel pricing and ratings
- **Data quality issues** and cleaning strategies

## 📊 Dataset

The project uses a CSV dataset containing hotel listings with the following fields:
- Hotel Name
- City
- Price per Night
- Rating (1-5 scale)
- Number of Reviews
- Room Type
- Amenities
- Availability Status

## 🏗️ Project Structure

```
tests/
├── data/
│   └── hotel_data.csv          # Raw hotel data
├── clean_data.py               # Data cleaning and preprocessing
├── eda.py                      # Exploratory data analysis
├── main.py                     # Main analysis pipeline
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## 🚀 Quick Start

### 1. Environment Setup

```bash
# Create virtual environment
python -m venv hotel_analysis_env

# Activate virtual environment
# On macOS/Linux:
source hotel_analysis_env/bin/activate
# On Windows:
# hotel_analysis_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Analysis

```bash
# Run the complete analysis pipeline
python main.py
```

## 📋 Analysis Pipeline

The project follows a structured 7-step analysis pipeline:

1. **Data Loading** - Load CSV data with error handling
2. **Data Quality Check** - Identify missing values, duplicates, and data types
3. **Data Cleaning** - Handle missing values, remove duplicates, standardize formats
4. **Amenities Normalization** - Convert amenities to binary features
5. **Exploratory Analysis** - Generate insights and visualizations
6. **Insight Generation** - Create actionable business insights
7. **Results Export** - Save insights to text file and generate charts

## 📈 Key Analyses

### City Pricing Analysis
- Average hotel prices by city
- Price distribution comparisons
- City ranking by affordability

### Price vs Rating Relationship
- Correlation analysis
- Statistical significance testing
- Price quartile analysis

### Room Type Impact
- Price differences across room types
- Rating variations by room category
- Review count analysis

### Amenities Impact
- Price premium for specific amenities
- Rating impact of amenity presence
- Feature importance ranking

## 📊 Output Files

Running the analysis generates:

- **`hotel_analysis_results.txt`** - Comprehensive text summary of insights
- **`pricing_by_city.png`** - City pricing visualizations
- **`price_rating_relationship.png`** - Price vs rating analysis charts
- **`room_type_analysis.png`** - Room type impact visualizations
- **`amenities_impact.png`** - Amenities effect analysis

## 🛠️ Technical Details

### Dependencies
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **matplotlib** - Basic plotting
- **seaborn** - Statistical visualizations
- **scipy** - Statistical testing
- **jupyter** - Interactive development (optional)

### Data Cleaning Features
- Missing value imputation (median for numeric, mode for categorical)
- Duplicate removal
- Data type validation
- Outlier handling
- Amenity text normalization

### Statistical Methods
- Correlation analysis
- ANOVA testing
- Descriptive statistics
- Distribution analysis
- Quartile analysis

## 🔍 Customization

### Adding New Analyses
1. Create new functions in `eda.py`
2. Import and call them in `main.py`
3. Update the insights generation in `generate_insights()`

### Modifying Data Sources
1. Update the file path in `main.py`
2. Adjust column names in analysis functions
3. Modify data type handling in `clean_data.py`

### Visualization Customization
1. Modify `setup_visualization_style()` in `eda.py`
2. Update plot parameters in individual analysis functions
3. Adjust figure sizes and color schemes

## 📝 Example Output

```
🏨 HOTEL DATA ANALYSIS PIPELINE
==================================================

📊 STEP 1: Loading Data
Data loaded successfully. Shape: (36, 8)

🔍 STEP 2: Data Quality Check
=== DATA QUALITY CHECK ===
Total rows: 36
Total columns: 8
...

💡 STEP 6: Generating Insights
=== KEY INSIGHTS ===
1. New York is the most expensive city with an average hotel price of $374.59 per night.
2. There is a weak correlation (0.123) between hotel prices and ratings...
3. Suite rooms are the most expensive, costing $320.45 more on average than Economy rooms.
4. Hotels with 'Parking' command the highest price premium, costing $45.23 more on average.
5. The dataset contains 36 hotels across 6 cities, with an average price of $298.47 and average rating of 3.4/5.0.

✅ ANALYSIS COMPLETED SUCCESSFULLY!
```

## 🤝 Contributing

To extend this project:

1. **Add new analysis functions** to `eda.py`
2. **Enhance data cleaning** in `clean_data.py`
3. **Improve visualizations** with additional chart types
4. **Add statistical tests** for deeper insights
5. **Create interactive dashboards** using Streamlit or Plotly

## 📚 Learning Outcomes

This project demonstrates:
- **Data cleaning best practices**
- **Exploratory data analysis techniques**
- **Statistical analysis methods**
- **Data visualization principles**
- **Modular code organization**
- **Automated analysis pipelines**

## 🎓 Next Steps

After running the analysis:
1. Review generated insights for business decisions
2. Explore additional data sources for deeper analysis
3. Build predictive models for price forecasting
4. Create interactive dashboards for stakeholders
5. Implement real-time data processing for live hotel data

---

**Happy Analyzing! 🏨📊✨**
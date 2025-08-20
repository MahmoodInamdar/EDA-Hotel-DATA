#!/usr/bin/env python3
"""
Hotel Data Analysis Pipeline
Main script to run the complete hotel data analysis
"""

import os
import sys
from datetime import datetime
from clean_data import load_data, check_data_quality, clean_data, normalize_amenities, get_cleaning_summary
from eda import (
    setup_visualization_style, analyze_pricing_by_city, analyze_price_rating_relationship,
    analyze_room_type_impact, analyze_amenities_impact, generate_insights
)

def save_results_to_file(insights, filename="hotel_analysis_results.txt"):
    """
    Save analysis results to a text file
    
    Args:
        insights (list): List of insight strings
        filename (str): Output filename
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(filename, 'w') as f:
        f.write("HOTEL DATA ANALYSIS RESULTS\n")
        f.write("=" * 50 + "\n")
        f.write(f"Generated on: {timestamp}\n\n")
        
        f.write("KEY INSIGHTS:\n")
        f.write("-" * 20 + "\n")
        for i, insight in enumerate(insights, 1):
            f.write(f"{insight}\n")
        
        f.write("\n" + "=" * 50 + "\n")
        f.write("Analysis completed successfully!\n")
    
    print(f"\nResults saved to: {filename}")

def main():
    """
    Main function to run the complete hotel data analysis pipeline
    """
    print("🏨 HOTEL DATA ANALYSIS PIPELINE")
    print("=" * 50)
    
    # Set up visualization style
    setup_visualization_style()
    
    # Step 1: Load data
    print("\n📊 STEP 1: Loading Data")
    data_file = "data/hotel_data.csv"
    
    if not os.path.exists(data_file):
        print(f"❌ Error: Data file {data_file} not found!")
        print("Please ensure the data file exists in the data/ directory.")
        sys.exit(1)
    
    df = load_data(data_file)
    if df is None:
        print("❌ Failed to load data. Exiting.")
        sys.exit(1)
    
    # Step 2: Data quality check
    print("\n🔍 STEP 2: Data Quality Check")
    check_data_quality(df)
    
    # Step 3: Data cleaning
    print("\n🧹 STEP 3: Data Cleaning")
    df_clean = clean_data(df)
    get_cleaning_summary(df, df_clean)
    
    # Step 4: Normalize amenities
    print("\n⚙️ STEP 4: Normalizing Amenities")
    df_clean = normalize_amenities(df_clean)
    
    # Step 5: Exploratory Data Analysis
    print("\n📈 STEP 5: Exploratory Data Analysis")
    
    # 5.1: Pricing analysis by city
    city_pricing = analyze_pricing_by_city(df_clean)
    
    # 5.2: Price vs Rating relationship
    price_rating_corr = analyze_price_rating_relationship(df_clean)
    
    # 5.3: Room type impact analysis
    room_type_analysis = analyze_room_type_impact(df_clean)
    
    # 5.4: Amenities impact analysis
    amenity_analysis = analyze_amenities_impact(df_clean)
    
    # Step 6: Generate insights
    print("\n💡 STEP 6: Generating Insights")
    insights = generate_insights(
        df_clean, city_pricing, price_rating_corr, 
        room_type_analysis, amenity_analysis
    )
    
    # Step 7: Save results
    print("\n💾 STEP 7: Saving Results")
    save_results_to_file(insights)
    
    # Step 8: Summary
    print("\n✅ ANALYSIS COMPLETED SUCCESSFULLY!")
    print("=" * 50)
    print("Generated files:")
    print("• hotel_analysis_results.txt - Text summary of insights")
    print("• pricing_by_city.png - City pricing visualizations")
    print("• price_rating_relationship.png - Price vs rating analysis")
    print("• room_type_analysis.png - Room type impact analysis")
    print("• amenities_impact.png - Amenities impact analysis")
    print("\n🎯 Next steps: Review the insights and visualizations to inform business decisions!")

if __name__ == "__main__":
    main()
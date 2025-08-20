import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

def setup_visualization_style():
    """
    Set up consistent visualization style for all plots
    """
    plt.style.use('default')
    sns.set_palette("husl")
    plt.rcParams['figure.figsize'] = (12, 8)
    plt.rcParams['font.size'] = 10

def analyze_pricing_by_city(df):
    """
    Analyze average hotel prices by city
    
    Args:
        df (pd.DataFrame): Cleaned hotel data
        
    Returns:
        pd.DataFrame: Summary statistics by city
    """
    print("\n=== PRICING ANALYSIS BY CITY ===")
    
    # Calculate summary statistics by city
    city_pricing = df.groupby('City')['Price per Night'].agg([
        'count', 'mean', 'median', 'std', 'min', 'max'
    ]).round(2)
    
    city_pricing.columns = ['Hotel Count', 'Avg Price', 'Median Price', 'Std Dev', 'Min Price', 'Max Price']
    city_pricing = city_pricing.sort_values('Avg Price', ascending=False)
    
    print(city_pricing)
    
    # Create visualization
    plt.figure(figsize=(12, 6))
    
    # Bar plot of average prices by city
    plt.subplot(1, 2, 1)
    city_pricing['Avg Price'].plot(kind='bar', color='skyblue', edgecolor='black')
    plt.title('Average Hotel Price by City')
    plt.xlabel('City')
    plt.ylabel('Price per Night ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Box plot of price distribution by city
    plt.subplot(1, 2, 2)
    df.boxplot(column='Price per Night', by='City', ax=plt.gca())
    plt.title('Price Distribution by City')
    plt.suptitle('')  # Remove default suptitle
    plt.xlabel('City')
    plt.ylabel('Price per Night ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    plt.savefig('pricing_by_city.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return city_pricing

def analyze_price_rating_relationship(df):
    """
    Analyze the relationship between price and rating
    
    Args:
        df (pd.DataFrame): Cleaned hotel data
    """
    print("\n=== PRICE vs RATING ANALYSIS ===")
    
    # Calculate correlation
    correlation = df['Price per Night'].corr(df['Rating'])
    print(f"Correlation between Price and Rating: {correlation:.3f}")
    
    # Create visualization
    plt.figure(figsize=(15, 5))
    
    # Scatter plot
    plt.subplot(1, 3, 1)
    plt.scatter(df['Rating'], df['Price per Night'], alpha=0.6, s=50)
    plt.xlabel('Rating')
    plt.ylabel('Price per Night ($)')
    plt.title(f'Price vs Rating\nCorrelation: {correlation:.3f}')
    
    # Add trend line
    z = np.polyfit(df['Rating'], df['Price per Night'], 1)
    p = np.poly1d(z)
    plt.plot(df['Rating'], p(df['Rating']), "r--", alpha=0.8)
    
    # Price distribution by rating
    plt.subplot(1, 3, 2)
    df.boxplot(column='Price per Night', by='Rating', ax=plt.gca())
    plt.title('Price Distribution by Rating')
    plt.suptitle('')
    plt.xlabel('Rating')
    plt.ylabel('Price per Night ($)')
    
    # Rating distribution by price quartiles
    plt.subplot(1, 3, 3)
    df['Price_Quartile'] = pd.qcut(df['Price per Night'], q=4, labels=['Q1', 'Q2', 'Q3', 'Q4'])
    df.boxplot(column='Rating', by='Price_Quartile', ax=plt.gca())
    plt.title('Rating by Price Quartile')
    plt.suptitle('')
    plt.xlabel('Price Quartile')
    plt.ylabel('Rating')
    
    plt.tight_layout()
    plt.savefig('price_rating_relationship.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Statistical test
    price_quartiles = pd.qcut(df['Price per Night'], q=4, labels=False)
    f_stat, p_value = stats.f_oneway(*[df[price_quartiles == i]['Rating'] for i in range(4)])
    print(f"ANOVA test - F-statistic: {f_stat:.3f}, p-value: {p_value:.3f}")
    
    return correlation

def analyze_room_type_impact(df):
    """
    Analyze how room type impacts price and review count
    
    Args:
        df (pd.DataFrame): Cleaned hotel data
    """
    print("\n=== ROOM TYPE IMPACT ANALYSIS ===")
    
    # Summary statistics by room type
    room_type_analysis = df.groupby('Room Type').agg({
        'Price per Night': ['count', 'mean', 'median', 'std'],
        'Rating': ['mean', 'median', 'std'],
        'Number of Reviews': ['mean', 'median', 'std']
    }).round(2)
    
    print("Room Type Analysis:")
    print(room_type_analysis)
    
    # Create visualization
    plt.figure(figsize=(15, 5))
    
    # Price by room type
    plt.subplot(1, 3, 1)
    df.boxplot(column='Price per Night', by='Room Type', ax=plt.gca())
    plt.title('Price Distribution by Room Type')
    plt.suptitle('')
    plt.xlabel('Room Type')
    plt.ylabel('Price per Night ($)')
    plt.xticks(rotation=45)
    
    # Rating by room type
    plt.subplot(1, 3, 2)
    df.boxplot(column='Rating', by='Room Type', ax=plt.gca())
    plt.title('Rating Distribution by Room Type')
    plt.suptitle('')
    plt.xlabel('Room Type')
    plt.ylabel('Rating')
    plt.xticks(rotation=45)
    
    # Review count by room type
    plt.subplot(1, 3, 3)
    df.boxplot(column='Number of Reviews', by='Room Type', ax=plt.gca())
    plt.title('Review Count by Room Type')
    plt.suptitle('')
    plt.xlabel('Room Type')
    plt.ylabel('Number of Reviews')
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.savefig('room_type_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return room_type_analysis

def analyze_amenities_impact(df):
    """
    Analyze the impact of amenities on price and rating
    
    Args:
        df (pd.DataFrame): Cleaned hotel data with normalized amenities
    """
    print("\n=== AMENITIES IMPACT ANALYSIS ===")
    
    # Get amenity columns
    amenity_cols = [col for col in df.columns if col.startswith('Amenity_')]
    
    if not amenity_cols:
        print("No normalized amenity columns found. Run normalize_amenities() first.")
        return None
    
    # Analyze each amenity
    amenity_analysis = []
    
    for amenity_col in amenity_cols:
        amenity_name = amenity_col.replace('Amenity_', '').replace('_', ' ')
        
        # Filter data by amenity presence
        with_amenity = df[df[amenity_col] == 1]
        without_amenity = df[df[amenity_col] == 0]
        
        if len(with_amenity) > 0 and len(without_amenity) > 0:
            price_diff = with_amenity['Price per Night'].mean() - without_amenity['Price per Night'].mean()
            rating_diff = with_amenity['Rating'].mean() - without_amenity['Rating'].mean()
            
            amenity_analysis.append({
                'Amenity': amenity_name,
                'Hotels_with_Amenity': len(with_amenity),
                'Hotels_without_Amenity': len(without_amenity),
                'Price_Difference': price_diff,
                'Rating_Difference': rating_diff,
                'Avg_Price_with': with_amenity['Price per Night'].mean(),
                'Avg_Price_without': without_amenity['Price per Night'].mean(),
                'Avg_Rating_with': with_amenity['Rating'].mean(),
                'Avg_Rating_without': without_amenity['Rating'].mean()
            })
    
    amenity_df = pd.DataFrame(amenity_analysis)
    amenity_df = amenity_df.sort_values('Price_Difference', ascending=False)
    
    print("Amenities Impact Analysis:")
    print(amenity_df.round(2))
    
    # Create visualization for top amenities by price impact
    top_amenities = amenity_df.head(8)
    
    plt.figure(figsize=(12, 6))
    
    # Price impact
    plt.subplot(1, 2, 1)
    bars = plt.barh(top_amenities['Amenity'], top_amenities['Price_Difference'], 
                    color=['green' if x > 0 else 'red' for x in top_amenities['Price_Difference']])
    plt.xlabel('Price Difference ($)')
    plt.title('Top Amenities by Price Impact')
    plt.axvline(x=0, color='black', linestyle='-', alpha=0.3)
    
    # Rating impact
    plt.subplot(1, 2, 2)
    bars = plt.barh(top_amenities['Amenity'], top_amenities['Rating_Difference'],
                    color=['green' if x > 0 else 'red' for x in top_amenities['Rating_Difference']])
    plt.xlabel('Rating Difference')
    plt.title('Top Amenities by Rating Impact')
    plt.axvline(x=0, color='black', linestyle='-', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('amenities_impact.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return amenity_df

def generate_insights(df, city_pricing, price_rating_corr, room_type_analysis, amenity_analysis):
    """
    Generate key insights from the analysis
    
    Args:
        df (pd.DataFrame): Cleaned hotel data
        city_pricing (pd.DataFrame): City pricing analysis
        price_rating_corr (float): Price-rating correlation
        room_type_analysis (pd.DataFrame): Room type analysis
        amenity_analysis (pd.DataFrame): Amenities analysis
    """
    print("\n=== KEY INSIGHTS ===")
    
    insights = []
    
    # Insight 1: Most expensive city
    most_expensive_city = city_pricing.index[0]
    most_expensive_avg = city_pricing.loc[most_expensive_city, 'Avg Price']
    insights.append(f"1. {most_expensive_city} is the most expensive city with an average hotel price of ${most_expensive_avg:.2f} per night.")
    
    # Insight 2: Price-rating relationship
    if price_rating_corr > 0.3:
        insights.append(f"2. There is a moderate positive correlation ({price_rating_corr:.3f}) between hotel prices and ratings, suggesting that more expensive hotels tend to have higher ratings.")
    elif price_rating_corr < -0.3:
        insights.append(f"2. There is a moderate negative correlation ({price_rating_corr:.3f}) between hotel prices and ratings, suggesting that more expensive hotels tend to have lower ratings.")
    else:
        insights.append(f"2. There is a weak correlation ({price_rating_corr:.3f}) between hotel prices and ratings, indicating little relationship between price and quality.")
    
    # Insight 3: Room type pricing
    if room_type_analysis is not None:
        room_price_means = room_type_analysis[('Price per Night', 'mean')]
        most_expensive_room = room_price_means.idxmax()
        least_expensive_room = room_price_means.idxmin()
        price_diff = room_price_means[most_expensive_room] - room_price_means[least_expensive_room]
        insights.append(f"3. {most_expensive_room} rooms are the most expensive, costing ${price_diff:.2f} more on average than {least_expensive_room} rooms.")
    
    # Insight 4: Amenities impact
    if amenity_analysis is not None and len(amenity_analysis) > 0:
        top_price_amenity = amenity_analysis.iloc[0]
        insights.append(f"4. Hotels with '{top_price_amenity['Amenity']}' command the highest price premium, costing ${top_price_amenity['Price_Difference']:.2f} more on average.")
    
    # Insight 5: Overall market summary
    total_hotels = len(df)
    avg_price = df['Price per Night'].mean()
    avg_rating = df['Rating'].mean()
    insights.append(f"5. The dataset contains {total_hotels} hotels across {len(df['City'].unique())} cities, with an average price of ${avg_price:.2f} and average rating of {avg_rating:.1f}/5.0.")
    
    # Print insights
    for insight in insights:
        print(insight)
    
    return insights

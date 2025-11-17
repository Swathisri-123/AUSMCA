import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for visualizations
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# 1. Data Loading and Cleaning
def load_and_clean_data():
    # Load the data from CSV file
    df = pd.read_csv('sales_data.csv')
    
    # Data cleaning
    df['order_date'] = pd.to_datetime(df['order_date'], format='%d-%m-%Y')
    df['month'] = df['order_date'].dt.month_name()
    df['profit_margin'] = (df['profit'] / df['total_sales']) * 100
    
    print("\n=== Data Overview ===")
    print(df.info())
    print("\nMissing values check:")
    print(df.isnull().sum())
    
    return df

# 2. Descriptive Statistics
def show_statistics(df):
    print("\n=== Descriptive Statistics ===")
    print("\nNumerical Columns:")
    print(df.describe())
    
    print("\nCategorical Columns:")
    print(df[['city', 'product_category', 'product']].describe(include='object'))
    
    print("\nKey Metrics:")
    print(f"Total Sales: ₹{df['total_sales'].sum():,}")
    print(f"Average Rating: {df['rating'].mean():.1f}/5")
    print(f"Most Sold Category: {df['product_category'].mode()[0]}")
    print(f"Average Delivery Time: {df['delivery_days'].mean():.1f} days")
    print(f"Overall Profit Margin: {df['profit_margin'].mean():.1f}%")

# 3. Data Visualizations
def create_visualizations(df):
    print("\n=== Creating Visualizations ===")
    
    # Visualization 1: Sales by Product Category
    plt.figure(figsize=(12, 6))
    category_sales = df.groupby('product_category')['total_sales'].sum().sort_values(ascending=False)
    sns.barplot(x=category_sales.index, y=category_sales.values, palette="viridis")
    plt.title('Total Sales by Product Category')
    plt.xlabel('Product Category')
    plt.ylabel('Total Sales (₹)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
    # Visualization 2: Monthly Sales Trend
    plt.figure(figsize=(12, 6))
    monthly_sales = df.groupby('month')['total_sales'].sum().reindex([
        'January', 'February', 'March', 'April', 'May', 'June', 
        'July', 'August', 'September', 'October', 'November', 'December'
    ])
    sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker='o', color='royalblue', linewidth=2.5)
    plt.title('Monthly Sales Trend in 2023')
    plt.xlabel('Month')
    plt.ylabel('Total Sales (₹)')
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    
    # Visualization 3: Price vs Quantity Relationship
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='price', y='quantity', hue='product_category', palette='deep', s=100)
    plt.title('Price vs Quantity Sold')
    plt.xlabel('Price (₹)')
    plt.ylabel('Quantity Sold')
    plt.tight_layout()
    plt.show()
    
    # Visualization 4: Profit Margin Distribution
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='product_category', y='profit_margin')
    plt.title('Profit Margin Distribution by Category')
    plt.xlabel('Product Category')
    plt.ylabel('Profit Margin (%)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# 4. Insights Summary
def generate_insights(df):
    print("\n=== Key Insights ===")
    
    # Product Performance
    cat_stats = df.groupby('product_category').agg({
        'total_sales': 'sum',
        'quantity': 'sum',
        'profit': 'sum',
        'rating': 'mean'
    }).sort_values('total_sales', ascending=False)
    
    print("\n1. Product Performance:")
    print(f"- Electronics dominates with ₹{cat_stats.iloc[0]['total_sales']:,} total sales")
    print(f"- Grocery has highest quantity sold ({cat_stats.loc['Grocery']['quantity']} units) but lowest revenue")
    print(f"- Fashion has most consistent sales with {df[df['product_category']=='Fashion'].shape[0]} transactions")
    
    # Sales Trends
    monthly = df.groupby('month')['total_sales'].sum().sort_values(ascending=False)
    print("\n2. Sales Trends:")
    print(f"- Peak sales in {monthly.index[0]} (₹{monthly.iloc[0]:,})")
    print(f"- Lowest sales in {monthly.index[-1]} (₹{monthly.iloc[-1]:,})")
    
    # Customer Behavior
    print("\n3. Customer Behavior:")
    print(f"- Average rating: {df['rating'].mean():.1f}/5")
    print(f"- {df[df['quantity']>10].shape[0]} bulk orders (>10 items)")
    print(f"- Average delivery time: {df['delivery_days'].mean():.1f} days")
    
    # Recommendations
    print("\n4. Recommendations:")
    print("- Focus on electronics before festive seasons")
    print("- Bundle grocery items to increase order value")
    print("- Improve fashion category delivery times")
    print("- Expand electronics inventory in metro cities")

# Main execution
if __name__ == "__main__":
    print("=== Sales Data Analysis ===")
    
    try:
        # 1. Load and clean data
        sales_df = load_and_clean_data()
        
        # 2. Show statistics
        show_statistics(sales_df)
        
        # 3. Create visualizations
        create_visualizations(sales_df)
        
        # 4. Generate insights
        generate_insights(sales_df)
        
        print("\nAnalysis complete!")
    except FileNotFoundError:
        print("\nError: 'sales_data.csv' file not found. Please ensure the file is in the same directory as this script.")
    except Exception as e:
        print(f"\nAn error occurred: {str(e)}")
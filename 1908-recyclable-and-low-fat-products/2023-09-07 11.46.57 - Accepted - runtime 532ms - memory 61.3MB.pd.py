import pandas as pd

def find_products(products: pd.DataFrame) -> pd.DataFrame:
    # Filter based on conditions: low_fats = 'Y' and recyclable = 'Y'
    filtered_products = products[(products['low_fats'] == 'Y') & (products['recyclable'] == 'Y')]
    
    # Return only the product_id column
    return filtered_products[['product_id']]
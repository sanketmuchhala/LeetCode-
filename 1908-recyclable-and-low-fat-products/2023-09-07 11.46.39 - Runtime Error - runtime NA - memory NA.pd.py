import pandas as pd

def find_products(products: pd.DataFrame) -> pd.DataFrame:
    filtered_products = products[(products['low_fats']=="Y") and (products['recyclable']=="Y")]
    return filtered_products[['product_id']]
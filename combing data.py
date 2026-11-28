import pandas as pd


portions_data1 = {
    'order_id': [2, 1, 3],
    'item_name': ['Burger', 'Pizza', 'Salad'],
    'quantity': [2, 1, 3]
}
orders_df = pd.DataFrame(portions_data1)

portions_data2 = {
    'order_id': [1, 2, 3],
    'portion': ['Large', 'Medium', 'Small']
}

portions_df = pd.DataFrame(portions_data2)
combined_df = pd.merge(orders_df, portions_df, on='order_id')
print(combined_df)

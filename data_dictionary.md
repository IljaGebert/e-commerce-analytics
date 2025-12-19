gmv  
Gross Merchandise Value of the order, calculated as the sum of item prices 
from order_items (excluding freight).

n_items  
Number of distinct items in an order, based on order_item_id count.

delivery_days  
Number of days between order purchase timestamp and customer delivery date.

has_missing_items  
Boolean flag indicating whether an order has no matching records 
in order_items.

has_payment  
Boolean flag indicating whether at least one payment record exists 
for the order.

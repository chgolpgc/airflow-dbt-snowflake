select 
    * 
from 
    {{ref('fact_orders')}}
where
    item_discount_sales_amount > 0 
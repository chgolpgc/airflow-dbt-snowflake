SELECT
    orders.*
    , order_item_summary.gross_item_sales_amount
    , order_item_summary.item_discount_sales_amount
FROM {{ ref('stg_tpch_orders') }} AS orders
LEFT JOIN {{ ref('int_order_items_summary') }} AS order_item_summary
    ON orders.order_key = order_item_summary.order_key

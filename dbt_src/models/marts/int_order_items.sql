SELECT
    lineitem.order_item_key
    , lineitem.part_key
    , lineitem.line_number
    , lineitem.extended_price
    , orders.order_key
    , orders.customer_key
    , orders.order_date
    , {{ discounted_amount('lineitem.extended_price', 'lineitem.discount_percentage') }} AS item_discounted_amount
FROM {{ ref('stg_tpch_orders') }} AS orders
LEFT JOIN {{ ref('stg_tpch_line_items') }} AS lineitem
    ON orders.order_key = lineitem.order_key
ORDER BY
    orders.order_date

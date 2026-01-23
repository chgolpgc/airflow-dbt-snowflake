WITH cte_orders AS (
    SELECT
        o_orderkey AS order_key
        , o_custkey AS customer_key
        , o_orderstatus AS status_code
        , o_totalprice AS total_price
        , o_orderdate AS order_date
    FROM
        {{ source('tpch', 'orders') }}
)

SELECT *
FROM
    cte_orders

{% macro discounted_amount(original_price, discount, scale = 2) %}
    ( -1 * {{original_price}} * {{discount}})::decimal(16, {{scale}})
{% endmacro %}
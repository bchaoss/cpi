{% macro publish_data() %}
  {% set cpi_export_query %}
    COPY (
      SELECT *
      FROM {{ ref('cpi') }}
      ORDER BY month_date, category_code
    )
    TO '../data/cpi-monthly.csv'
    (FORMAT CSV, HEADER true, OVERWRITE_OR_IGNORE true)
  {% endset %}

  {% set category_export_query %}
    COPY (
      SELECT *
      FROM {{ ref('item_structure') }}
      ORDER BY category1_code, category2_code, category3_code, category4_code
    )
    TO '../data/cpi-categories.csv'
    (FORMAT CSV, HEADER true, OVERWRITE_OR_IGNORE true)
  {% endset %}

  {% do run_query(cpi_export_query) %}
  {% do run_query(category_export_query) %}
{% endmacro %}

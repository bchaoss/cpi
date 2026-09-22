{{ config(
  materialized='view',
  post_hook=[ "
    COPY {{ this }}
    TO '../frontend/public/data/cpi.json'
    (FORMAT JSON, ARRAY true)
  " ]
) }}

from {{ ref('stg_cpi_data') }} AS c
left join {{ ref('stg_relative_importance') }} AS i
  on c.month_date = i.month_date
  and c.item_code = i.item_code
inner join {{ ref('item_structure') }} AS a
  on c.item_code = a.category_code
select
  c.month_date,
  a.category_code,
  c.cpi,
  i.relative_importance
order by 1 desc, 2


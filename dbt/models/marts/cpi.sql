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
  a.category1_code,
  a.category1_name,
  a.category2_code,
  a.category2_name,
  a.category3_code,
  a.category3_name,
  a.category4_code,
  a.category4_name,
  c.cpi,
  i.relative_importance
order by 1 desc, 3,5,7,9


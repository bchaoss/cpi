{{ config(
  materialized='table',
  post_hook=[ "
    COPY (
      select *
      from {{ this }}
      order by 1,2,3
    )
    TO '../frontend/public/data/item_structure.json'
    (FORMAT JSON, ARRAY true)
  " ]
) }}

with base AS (
  from {{ ref('stg_item_structure') }}
  select *
),

hierarchy_groups AS (
  from base
  select
    *,
    group1: count(category1_code) over (order by row_id),
    group2: count(category2_code) over (order by row_id),
    group3: count(category3_code) over (order by row_id)
),

hierarchy AS (
  from hierarchy_groups
  select
    row_id,
    category1_code: last_value(category1_code ignore NULLS) over w1,
    category1_name: last_value(
                      case when category1_code is not NULL then category_name end ignore NULLS
                    ) over w1,

    category2_code: last_value(category2_code ignore NULLS) over w2,
    category2_name: last_value(
                      case when category2_code is not NULL then category_name end ignore NULLS
                    ) over w2,

    category3_code: last_value(category3_code ignore NULLS) over w3,
    category3_name: last_value(
                      case when category3_code is not NULL then category_name end ignore NULLS
                    ) over w3,

    category4_code,
    category4_name: case when category4_code is not NULL then category_name end

  window
    w1 AS (partition by group1 order by row_id),
    w2 AS (partition by group1, group2 order by row_id),
    w3 AS (partition by group1, group2, group3 order by row_id)
)
 
from hierarchy
select
  category1_code,
  category1_name,
  category2_code,
  category2_name,
  category3_code,
  category3_name,
  category4_code,
  category4_name,
  category_code: coalesce(category4_code, category3_code, category2_code, category1_code)

where category_code is not NULL
qualify row_number() over (
  partition by category_code
  order by category4_code nulls last, category3_code nulls last, category2_code nulls last
) = 1

order by row_id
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

hierarchy AS (
  from base
  select
    category1_code: last_value(all_items ignore NULLS) over w,
    category1_name: last_value(
      case when all_items is not NULL then item_title end ignore NULLS
    ) over w,

    category2_code: last_value(major_group ignore NULLS) over w,
    category2_name: last_value(
      case when major_group is not NULL then item_title end ignore NULLS
    ) over w,

    category3_code: last_value(expenditure_class ignore NULLS) over w,
    category3_name: last_value(
      case when expenditure_class is not NULL then item_title end ignore NULLS
    ) over w,

    category4_code: item_stratum,
    category4_name: case when item_stratum is not NULL then item_title end

  window w AS (
    order by row_id
    rows between unbounded preceding and current row
  )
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
  
where category1_code IS NOT NULL
  and (
    category4_code IS NOT NULL
    or category3_code IS NOT NULL
    or category2_code IS NOT NULL
    or category1_code IS NOT NULL
  )
qualify row_number() over (
  partition by category_code
  order by category4_code nulls last, category3_code nulls last, category2_code nulls last
) = 1
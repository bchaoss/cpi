from {{ source('local_bls_files', 'raw_item_structure') }}
select
  row_id: row_number() over (),
  category1_code: NULLIF(Trim("All Items"), ''),
  category2_code: NULLIF(Trim("Major Group"), ''),
  category3_code: NULLIF(Trim("Expenditure Class (EC)"), ''),
  category4_code: NULLIF(Trim("Item Stratum"), ''),
  category_name: NULLIF(Trim("Item Title"), '')
where "Entry Level Item (ELI)" is NULL

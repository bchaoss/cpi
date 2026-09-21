from {{ source('local_bls_files', 'raw_item_structure') }}
select
  row_id: row_number() over (),
  all_items: NULLIF(Trim("All Items"), ''),
  major_group: NULLIF(Trim("Major Group"), ''),
  expenditure_class: NULLIF(Trim("Expenditure Class (EC)"), ''),
  item_stratum: NULLIF(Trim("Item Stratum"), ''),
  item_title: NULLIF(Trim("Item Title"), '')
where "Entry Level Item (ELI)" is NULL

with base AS (
  from {{ source('local_bls_files', 'raw_aspect') }}
  select *
  where footnote_codes IS NULL
    and Trim(aspect_type) = 'I'
    and year >= year(current_date) - 3
    and ( period like 'M%' and period != 'M13' )
    and Trim(series_id) like 'CUUR0000%'
)

from base
select
  month_date: make_date(
      year,
      substr(period, 2, 2)::INT,
      1
    ),
  item_code: substr(Trim(series_id), 9),
  relative_importance: value::DOUBLE

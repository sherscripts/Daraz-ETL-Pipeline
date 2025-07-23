{{config(
    materialized= 'table'
)}}
SELECT title,sum(unit_sold)  as total_unit_sold,book_id
FROM {{ref('incremental')}}
where unit_sold>1000
group by title,price,book_id
order by total_unit_sold  DESC
LIMIT 5
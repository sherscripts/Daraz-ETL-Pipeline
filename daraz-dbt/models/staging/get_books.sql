{{config(
    materialized= 'view'
)}}
select * from {{ ref('cleaned_books_data') }}
{% snapshot top_selling_snapshot %}
{{
    config(
        target_schema='snapshot',
        strategy='check',
        unique_key='book_id',
        check_cols=['total_unit_sold','title','price'],
    )
}}

SELECT 
    {{ generate_surrogate_key(["title", "price"]) }} AS book_id,
    SUM(unit_sold) AS total_unit_sold,
    title,
    price
FROM {{ ref('cleaned_books_data') }}
WHERE unit_sold > 1000
GROUP BY title, price

{% endsnapshot %}

{{ config(
    materialized='incremental',
    unique_key='book_id'
) }}

SELECT 
    *, 
    {{ generate_surrogate_key(['title', 'price']) }} AS book_id, 
    current_timestamp AS scrapped_at
FROM {{ ref('get_books') }}

{% if is_incremental() %}
  WHERE current_timestamp > (SELECT MAX(scrapped_at) FROM {{ this }})
{% endif %}

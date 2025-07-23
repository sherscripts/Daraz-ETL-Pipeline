{% macro generate_surrogate_key(columns) %}
   md5({{columns | join ("|| '-' ||")}})
{% endmacro %}
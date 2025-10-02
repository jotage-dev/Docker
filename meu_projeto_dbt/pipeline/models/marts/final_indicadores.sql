WITH base AS (
    SELECT * FROM {{ ref('stg_meusdados') }}
)
SELECT
    country,
    child_mort,
    income,
    life_expec,
    gdpp,
    ROUND(child_mort / life_expec, 2) AS mortality_ratio
FROM base

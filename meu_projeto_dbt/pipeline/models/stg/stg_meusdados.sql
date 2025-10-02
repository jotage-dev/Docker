-- models/stg/stg_indicadores_paises.sql
SELECT
    country,
    child_mort,
    exports,
    health,
    imports,
    income,
    inflation,
    life_expec,
    total_fer,
    gdpp
FROM public.indicadores_paises

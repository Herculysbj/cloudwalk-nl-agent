def generate_sql(parsed: dict) -> str:
    metric = parsed["metric"]
    dims = parsed["dimensions"]
    time = parsed["time"]

    select_parts = []
    group_parts = []

    if time == "weekday":
        select_parts.append("STRFTIME('%w', day) AS weekday")
        group_parts.append("weekday")

    for d in dims:
        select_parts.append(d)
        group_parts.append(d)

    if metric == "tpv":
        select_parts.append("SUM(amount_transacted) AS value")
    else:
        select_parts.append(
            "SUM(amount_transacted) * 1.0 / SUM(quantity_transactions) AS value"
        )

    select_clause = ", ".join(select_parts)
    sql = f"""
    SELECT {select_clause}
    FROM transactions
    """

    if group_parts:
        sql += " GROUP BY " + ", ".join(group_parts)

    sql += " ORDER BY value DESC"

    return sql
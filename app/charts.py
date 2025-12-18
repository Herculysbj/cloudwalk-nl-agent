import plotly.express as px

def render_chart(df, parsed):
    if parsed["time"] == "weekday":
        fig = px.line(df, x="weekday", y="value", title="TPV by Weekday")
    elif len(parsed["dimensions"]) == 1:
        dim = parsed["dimensions"][0]
        fig = px.bar(df, x=dim, y="value", title=f"{parsed['metric'].upper()} by {dim}")
    else:
        fig = px.bar(df, y="value", title="Result")

    return fig
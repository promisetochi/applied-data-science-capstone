import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

# Load SpaceX launch dataset
DATA_URL = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv"
spacex_df = pd.read_csv(DATA_URL)
max_payload = int(spacex_df["Payload Mass (kg)"].max())
min_payload = int(spacex_df["Payload Mass (kg)"].min())

app = dash.Dash(__name__)
app.title = "SpaceX Launch Records Dashboard"

app.layout = html.Div(
    style={"fontFamily": "Arial, sans-serif", "padding": "16px 28px"},
    children=[
        html.H1(
            "SpaceX Launch Records Dashboard",
            style={"textAlign": "center", "color": "#0B1F3A", "fontSize": "28px"},
        ),
        dcc.Dropdown(
            id="site-dropdown",
            options=[
                {"label": "All Sites", "value": "ALL"},
                {"label": "CCAFS LC-40", "value": "CCAFS LC-40"},
                {"label": "VAFB SLC-4E", "value": "VAFB SLC-4E"},
                {"label": "KSC LC-39A", "value": "KSC LC-39A"},
                {"label": "CCAFS SLC-40", "value": "CCAFS SLC-40"},
            ],
            value="ALL",
            placeholder="Select a Launch Site here",
            searchable=True,
        ),
        html.Br(),
        html.Div(dcc.Graph(id="success-pie-chart")),
        html.Br(),
        html.P("Payload range (Kg):", style={"fontWeight": "bold"}),
        dcc.RangeSlider(
            id="payload-slider",
            min=0,
            max=10000,
            step=1000,
            marks={i: f"{i:,}" for i in range(0, 10001, 2000)},
            value=[min_payload, max_payload],
        ),
        html.Div(dcc.Graph(id="success-payload-scatter-chart")),
    ],
)


@app.callback(
    Output("success-pie-chart", "figure"),
    Input("site-dropdown", "value"),
)
def get_pie_chart(entered_site):
    if entered_site == "ALL":
        return px.pie(
            spacex_df,
            values="class",
            names="Launch Site",
            title="Total Successful Launches by Site",
        )
    filtered = spacex_df[spacex_df["Launch Site"] == entered_site]
    counts = filtered["class"].value_counts().reset_index()
    counts.columns = ["Outcome", "Count"]
    counts["Label"] = counts["Outcome"].map({1: "Success (1)", 0: "Failure (0)"})
    return px.pie(
        counts,
        values="Count",
        names="Label",
        title=f"Total Launch Outcomes for Site: {entered_site}",
        color="Label",
        color_discrete_map={"Success (1)": "#0D9488", "Failure (0)": "#DC2626"},
    )


@app.callback(
    Output("success-payload-scatter-chart", "figure"),
    [Input("site-dropdown", "value"), Input("payload-slider", "value")],
)
def get_scatter_chart(entered_site, payload_range):
    low, high = payload_range
    dff = spacex_df[
        (spacex_df["Payload Mass (kg)"] >= low)
        & (spacex_df["Payload Mass (kg)"] <= high)
    ]
    if entered_site != "ALL":
        dff = dff[dff["Launch Site"] == entered_site]
        title = f"Correlation between Payload and Success for {entered_site}"
    else:
        title = f"Correlation between Payload and Success for All Sites ({low:,}–{high:,} kg)"
    return px.scatter(
        dff,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        title=title,
        labels={"class": "Landing Outcome (0=Fail, 1=Success)"},
    )


if __name__ == "__main__":
    app.run(debug=True)

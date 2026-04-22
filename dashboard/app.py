import dash
from dash import dcc, html
import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc

# Load data
df = pd.read_csv("data/spotify.csv")
df_sample = df.sample(4000)
# -------- KPI METRICS --------
avg_popularity = round(df['popularity'].mean(), 2)
avg_energy = round(df['energy'].mean(), 2)
avg_dance = round(df['danceability'].mean(), 2)
total_tracks = len(df)
# App setup
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.DARKLY])
app.title = "Spotify Analytics"

# -------- LANDING PAGE --------
landing_page = html.Div(
    style={
        "height": "100vh",
        "background": "linear-gradient(135deg, #1DB954, #191414)",
        "display": "flex",
        "flexDirection": "column",
        "justifyContent": "center",
        "alignItems": "center",
        "color": "white"
    },
    children=[
        html.H1("🎧 Spotify Analytics", style={"fontSize": "60px"}),
        html.P("Explore Music Data Insights", style={"fontSize": "20px"}),
        html.Br(),

        dbc.Button(
            "Enter Dashboard",
            href="/dashboard",
            color="success",
            size="lg"
        )
    ]
)

# -------- DASHBOARD PAGE --------
dashboard_page = html.Div([
    html.H2(
    "🎵 Spotify Analytics Dashboard",
    style={
        'textAlign': 'center',
        'color': '#1DB954',
        'fontWeight': 'bold',
        'fontSize': '30px'
    }
),
        html.Br(),

    # -------- KPI CARDS --------
    dbc.Row([
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H6("Avg Popularity"),
                html.H3(avg_popularity, style={"color": "#1DB954"})
            ])
        ], style={"textAlign": "center"}), width=3),

        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H6("Avg Energy"),
                html.H3(avg_energy, style={"color": "#00CEC9"})
            ])
        ], style={"textAlign": "center"}), width=3),

        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H6("Avg Danceability"),
                html.H3(avg_dance, style={"color": "#FD79A8"})
            ])
        ], style={"textAlign": "center"}), width=3),

        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H6("Total Tracks"),
                html.H3(total_tracks, style={"color": "#FDCB6E"})
            ])
        ], style={"textAlign": "center"}), width=3),
    ]),

    html.Br(),

    html.Br(),

    dbc.Row([
        dbc.Col(dcc.Graph(
            figure=px.scatter(df_sample, x='energy', y='danceability',
                              color='popularity',
                              title="Energy vs Danceability")
        ), width=6),

        dbc.Col(dcc.Graph(
            figure=px.histogram(df_sample, x='popularity',
                                title="Popularity Distribution")
        ), width=6)
    ]),

    dbc.Row([
        dbc.Col(dcc.Graph(
            figure=px.box(df_sample, x='track_genre', y='popularity',
                          title="Genre vs Popularity")
        ), width=6),

        dbc.Col(dcc.Graph(
            figure=px.bar(df['artists'].value_counts().head(10),
                          title="Top Artists")
        ), width=6)
    ]),

    dbc.Row([
        dbc.Col(dcc.Graph(
            figure=px.scatter(df_sample, x='valence', y='danceability',
                              title="Mood vs Danceability")
        ), width=6),

        dbc.Col(dcc.Graph(
            figure=px.scatter(df_sample, x='loudness', y='energy',
                              title="Loudness vs Energy")
        ), width=6)
    ])
])
dbc.Row([
    dbc.Col(dcc.Graph(
        figure=px.bar(
            df.groupby('track_genre')['popularity'].mean().sort_values(ascending=False).head(10),
            title="🎼 Top Genres by Average Popularity",
            labels={'value': 'Avg Popularity', 'index': 'Genre'},
            color_discrete_sequence=['#1DB954']
        )
    ), width=12)
]),
# -------- ROUTING --------
app.layout = html.Div([
    dcc.Location(id='url'),
    html.Div(id='page-content')
])

@app.callback(
    dash.dependencies.Output('page-content', 'children'),
    [dash.dependencies.Input('url', 'pathname')]
)
def display_page(pathname):
    if pathname == "/dashboard":
        return dashboard_page
    return landing_page

# Run app
if __name__ == "__main__":
    app.run(debug=True)
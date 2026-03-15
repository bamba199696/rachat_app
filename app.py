import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import dash_bootstrap_components as dbc

from database import save_simulation
from ai_optimizer import optimal_rate

app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.FLATLY]
)

server = app.server

app.layout = dbc.Container([

    html.H1("Simulateur Crédit Fintech"),

    dbc.Row([
        dbc.Col([
            dbc.Label("Capital"),
            dcc.Input(id="capital", type="number", value=10000000),

            dbc.Label("Durée (mois)"),
            dcc.Input(id="duree", type="number", value=120),

            dbc.Label("Taux (%)"),
            dcc.Input(id="taux", type="number", value=9.5),

            html.Br(),
            html.Button("Proposer taux IA", id="ai_button"),

            html.Div(id="ai_result")
        ])
    ]),

    html.Hr(),

    html.Div(id="mensualite_result")

])


@app.callback(
    Output("ai_result", "children"),
    Input("ai_button", "n_clicks"),
    Input("capital", "value"),
    Input("duree", "value")
)
def suggest_rate(n, capital, duree):

    if not n:
        return ""

    taux = optimal_rate(capital, duree)

    return f"Taux optimal IA : {round(taux*100,2)} %"


@app.callback(
    Output("mensualite_result", "children"),
    Input("capital", "value"),
    Input("taux", "value"),
    Input("duree", "value")
)
def compute_payment(capital, taux, duree):

    mensualite = capital*(taux/100)/12

    return f"Mensualité estimée : {round(mensualite,0)}"


if __name__ == "__main__":
    app.run(debug=True)
"""Tableau de bord Plotly Dash : résultats des lancements SpaceX.

Lancer avec :  python 7_spacex_dash_app.py   puis ouvrir http://127.0.0.1:8050
"""
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

URL = ("https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
       "IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv")
spacex_df = pd.read_csv(URL)
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()
sites = sorted(spacex_df['Launch Site'].unique())

app = Dash(__name__)

app.layout = html.Div(children=[
    html.H1('SpaceX Launch Records Dashboard',
            style={'textAlign': 'center', 'color': '#503D36', 'font-size': 40}),

    # TÂCHE 1 : menu déroulant des sites de lancement
    dcc.Dropdown(id='site-dropdown',
                 options=[{'label': 'All Sites', 'value': 'ALL'}] + [{'label': s, 'value': s} for s in sites],
                 value='ALL',
                 placeholder='Sélectionnez un site de lancement',
                 searchable=True),
    html.Br(),

    # TÂCHE 2 : diagramme à secteurs des succès
    html.Div(dcc.Graph(id='success-pie-chart')),
    html.Br(),

    html.P("Charge utile (kg) :"),
    # TÂCHE 3 : curseur de plage pour la charge utile
    dcc.RangeSlider(id='payload-slider', min=0, max=10000, step=1000,
                    marks={i: str(i) for i in range(0, 10001, 2500)},
                    value=[min_payload, max_payload]),

    # TÂCHE 4 : nuage de points charge utile vs résultat
    html.Div(dcc.Graph(id='success-payload-scatter-chart')),
])


# TÂCHE 2 : callback du diagramme à secteurs
@app.callback(Output('success-pie-chart', 'figure'),
              Input('site-dropdown', 'value'))
def get_pie_chart(entered_site):
    if entered_site == 'ALL':
        return px.pie(spacex_df[spacex_df['class'] == 1], names='Launch Site',
                      title='Total des lancements réussis par site')
    filtered = spacex_df[spacex_df['Launch Site'] == entered_site]
    counts = filtered['class'].value_counts().reset_index()
    counts.columns = ['class', 'count']
    return px.pie(counts, values='count', names='class',
                  title=f'Succès (1) et échecs (0) pour le site {entered_site}')


# TÂCHE 4 : callback du nuage de points
@app.callback(Output('success-payload-scatter-chart', 'figure'),
              [Input('site-dropdown', 'value'), Input('payload-slider', 'value')])
def get_scatter_chart(entered_site, payload_range):
    low, high = payload_range
    df = spacex_df[(spacex_df['Payload Mass (kg)'] >= low) & (spacex_df['Payload Mass (kg)'] <= high)]
    title = 'Corrélation charge utile / résultat pour tous les sites'
    if entered_site != 'ALL':
        df = df[df['Launch Site'] == entered_site]
        title = f'Corrélation charge utile / résultat pour {entered_site}'
    return px.scatter(df, x='Payload Mass (kg)', y='class', color='Booster Version Category', title=title)


if __name__ == '__main__':
    app.run(debug=False)

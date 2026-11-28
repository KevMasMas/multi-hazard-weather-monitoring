"""Shared offline layout and Plotly presentation conventions."""
from dash import dcc, html, dash_table
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.graph_objects as go

COLORS = ['#0072B2', '#E69F00', '#009E73', '#CC79A7']


def figure_base(fig, y, source):
    fig.update_layout(template='plotly_white', margin=dict(l=55, r=16, t=14, b=76),
        font=dict(family='Arial, sans-serif', size=12, color='#33465b'),
        colorway=COLORS, paper_bgcolor='white', plot_bgcolor='white',
        legend=dict(orientation='h', y=1.14, x=0),
        xaxis_title='Period', yaxis_title=y,
        annotations=[dict(text=source, x=0, y=-.32, xref='paper', yref='paper',
                          showarrow=False, xanchor='left', font=dict(size=10))])
    return fig


def empty_figure(message):
    fig = go.Figure()
    fig.update_layout(template='plotly_white', margin=dict(l=20, r=20, t=20, b=20),
        xaxis={'visible': False}, yaxis={'visible': False},
        annotations=[dict(text=message, x=.5, y=.5, xref='paper', yref='paper',
                          showarrow=False, font=dict(size=13, color='#526477'))])
    return fig


def panel(title, children, subtitle=None, class_name=''):
    return html.Section([html.H2(title), html.P(subtitle, className='caption') if subtitle else None,
                         *children], className='panel ' + class_name)


def graph(fig, name):
    return dcc.Graph(id=name, figure=fig, responsive=True,
        config={'displaylogo': False, 'scrollZoom': False}, className='chart',
        style={'height': '320px', 'minHeight': '320px', 'width': '100%'})


def metric(title, value, note):
    return dbc.Card([html.P(title, className='metric-label'),
                     html.Div(value, className='metric-value'), html.P(note, className='caption')],
                    className='metric-card')


def number(value, percent=False):
    if value is None or pd.isna(value):
        return 'Unavailable'
    return f'{value:.1%}' if percent else f'{value:,.0f}'


def table(frame, identifier, page_size=6):
    rows = frame.astype(object).where(pd.notna(frame), None).to_dict('records')
    return dash_table.DataTable(id=identifier,
        columns=[{'name': c.replace('_', ' ').title(), 'id': c} for c in frame],
        data=rows, page_size=page_size, sort_action='native', filter_action='native',
        style_table={'overflowX': 'auto'},
        style_cell={'textAlign': 'left', 'whiteSpace': 'normal', 'height': 'auto',
                    'fontFamily': 'Arial', 'fontSize': 12, 'padding': '9px',
                    'minWidth': '80px', 'maxWidth': '230px', 'overflowWrap': 'anywhere'},
        style_header={'fontWeight': 'bold', 'backgroundColor': '#edf3f8'})


def context(snapshot, error):
    result = []
    if error:
        result.append(html.Div(f'Refresh failed: {error}. '
            + ('Showing the last verified snapshot below.' if snapshot else 'No verified data available.'),
            className='alert error', role='alert'))
    if snapshot:
        result += [html.Div('Historical snapshot · not live weather', className='status-badge'),
            html.P(f'Batch: {snapshot.batch_id} · Spark data generated: {snapshot.data_generated_at_utc}'
                   f' · Context published: {snapshot.generated_at_utc}', className='batch'),
            html.Details([html.Summary('Verified batch reference'),
                          html.Code('Manifest SHA-256: ' + snapshot.manifest_sha256)])]
    return html.Div(result, className='context-block')

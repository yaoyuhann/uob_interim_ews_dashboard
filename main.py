"""
Moody's EWS Dashboard
A Dash-based Early Warning System dashboard with Portfolio and Company views.
"""

from dash import Dash, html, dcc
from dash.dependencies import Input, Output

# Initialize the Dash app
app = Dash(__name__)
app.title = "Moody's EWS Dashboard"

# Define color scheme
COLORS = {
    'primary': '#002B49',      # Moody's dark blue
    'secondary': '#0077C8',    # Moody's blue
    'accent': '#00A3E0',       # Light blue accent
    'background': '#F5F7FA',   # Light gray background
    'white': '#FFFFFF',
    'text': '#333333',
    'border': '#E0E4E8',
}

# Styles
HEADER_STYLE = {
    'backgroundColor': COLORS['primary'],
    'padding': '20px 40px',
    'marginBottom': '0',
}

TITLE_STYLE = {
    'color': COLORS['white'],
    'margin': '0',
    'fontSize': '28px',
    'fontWeight': '600',
    'fontFamily': '"Segoe UI", Arial, sans-serif',
}

TABS_STYLE = {
    'borderBottom': f'1px solid {COLORS["border"]}',
    'backgroundColor': COLORS['white'],
    'padding': '0 40px',
}

TAB_STYLE = {
    'padding': '16px 32px',
    'fontFamily': '"Segoe UI", Arial, sans-serif',
    'fontSize': '15px',
    'fontWeight': '500',
    'color': COLORS['text'],
    'backgroundColor': COLORS['white'],
    'border': 'none',
    'borderBottom': '3px solid transparent',
    'cursor': 'pointer',
}

TAB_SELECTED_STYLE = {
    **TAB_STYLE,
    'color': COLORS['secondary'],
    'borderBottom': f'3px solid {COLORS["secondary"]}',
    'backgroundColor': COLORS['white'],
}

CONTENT_STYLE = {
    'padding': '40px',
    'backgroundColor': COLORS['background'],
    'minHeight': 'calc(100vh - 140px)',
    'fontFamily': '"Segoe UI", Arial, sans-serif',
}

CARD_STYLE = {
    'backgroundColor': COLORS['white'],
    'borderRadius': '8px',
    'padding': '24px',
    'boxShadow': '0 2px 8px rgba(0, 0, 0, 0.08)',
}

# Portfolio View Content
portfolio_content = html.Div([
    html.Div([
        html.H2('Portfolio View', style={
            'color': COLORS['primary'],
            'marginTop': '0',
            'marginBottom': '16px',
            'fontSize': '22px',
        }),
        html.P('Monitor your entire portfolio with aggregated risk metrics and early warning signals.',
               style={'color': COLORS['text'], 'opacity': '0.7'}),
    ], style=CARD_STYLE),
], id='portfolio-content')

# Company View Content
company_content = html.Div([
    html.Div([
        html.H2('Company View', style={
            'color': COLORS['primary'],
            'marginTop': '0',
            'marginBottom': '16px',
            'fontSize': '22px',
        }),
        html.P('Analyze individual company risk profiles and early warning indicators.',
               style={'color': COLORS['text'], 'opacity': '0.7'}),
    ], style=CARD_STYLE),
], id='company-content')

# App Layout
app.layout = html.Div([
    # Header
    html.Div([
        html.H1("Moody's EWS Dashboard", style=TITLE_STYLE),
    ], style=HEADER_STYLE),
    
    # Tabs
    dcc.Tabs(
        id='main-tabs',
        value='portfolio',
        children=[
            dcc.Tab(
                label='Portfolio View',
                value='portfolio',
                style=TAB_STYLE,
                selected_style=TAB_SELECTED_STYLE,
            ),
            dcc.Tab(
                label='Company View',
                value='company',
                style=TAB_STYLE,
                selected_style=TAB_SELECTED_STYLE,
            ),
        ],
        style=TABS_STYLE,
    ),
    
    # Tab Content
    html.Div(id='tab-content', style=CONTENT_STYLE),
    
], style={
    'margin': '0',
    'padding': '0',
    'backgroundColor': COLORS['background'],
    'minHeight': '100vh',
})


# Callback to switch tab content
@app.callback(
    Output('tab-content', 'children'),
    Input('main-tabs', 'value')
)
def render_tab_content(tab):
    if tab == 'portfolio':
        return portfolio_content
    elif tab == 'company':
        return company_content
    return portfolio_content


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=8050)


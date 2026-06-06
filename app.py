import dash
import dash_bootstrap_components as dbc 
from dash import *
import pandas as p
import plotly.express as px
import matplotlib.pyplot as mp

app = dash.Dash(__name__)

result = p.read_csv("SEM 6 ANALYSIS.csv")
names=result.Students.unique()

case = html.Div([html.Center([
    html.Div([html.Center(['BCA 34 SEMESTER 6 ANALYSIS'], className='title')]),
    html.Div([
        html.Button([
            'Download Dataset', 
        ], id='resultdownload', className="btn large btn-info bttn"),
        dcc.Download(id='resultdown')
    ], className='title'),
    html.Br(),
    dbc.Container([
        dbc.Row([
            dbc.Row([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(
                            id='overallgraph',
                        )
                    ], className='drop'),
                ],  className='graph drop'),
            ], className="col-md-10 mt-5 drop"),
                                
            html.Br(),
            dbc.Row([
                dbc.Col([
                    dcc.Dropdown(
                        id='categories',
                        placeholder='Select Category',
                        searchable=True,
                        options=[{'label':'Management Information Systems', 'value':'MIS'},
                                {'label':'Advance Computer Technologies', 'value':'ACT'},
                                {'label':'Major Project', 'value':'PROJECT'},
                                {'label':'General Proficiency', 'value':'GP'},
                                {'label':'Semester 1', 'value':'SEM 1'},
                                {'label':'Semester 2', 'value':'SEM 2'},
                                {'label':'Semester 3', 'value':'SEM 3'},
                                {'label':'Semester 4', 'value':'SEM 4'},
                                {'label':'Semester 5', 'value':'SEM 5'},
                                {'label':'Semester 6', 'value':'SEM 6'},
                                {'label':'Semester 6 Percentage', 'value':'PERCENTAGE'},
                                {'label':'Grand Total', 'value':'GRAND TOTAL'},
                                {'label':'Grand Percentage', 'value':'GRAND PERCENTAGE'}],
                        className='mb-3 dropd'
                    )
                ]),
                dbc.Col([
                    dcc.Dropdown(
                        id='howmany',
                        placeholder='Select Value',
                        searchable=True,
                        options=[{'label': 'Top 20', 'value':20}, 
                                {'label': 'Top 10', 'value':10}, 
                                {'label': 'Top 5', 'value':5}],
                        className='mb-3 dropd'
                    )
                ]),
                dbc.Col([
                    dcc.Dropdown(
                        id='chart',
                        placeholder='Select Chart Type',
                        searchable=True,
                        options=[{'label': 'BAR', 'value':'bar'},
                                {'label': 'LINE', 'value':'line'}],
                        className='mb-3 dropd'
                    )
                ])
            ],  className="col-md-2 mt-5 drop")
        ])
    ], className="drop"),
                    
    html.Br(),
    html.Br(),
    html.Div(['COMPARE YOURSELF!'],className='subtitle'),
    html.Br(),
    dbc.Container([
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(
                            id='compare'
                        )
                    ], className='drop'),
                ],  className='graph drop'),
            ], className="col-md-10 mt-5 drop"),
                                    
            html.Br(),
            dbc.Row([
                dbc.Col([
                    dcc.Dropdown(
                        id='comp1',
                        placeholder='Select Name',
                        searchable=True,
                        options=names,
                        className='mb-3 dropdd'
                    )
                ]),
                dbc.Col([
                    dcc.Dropdown(
                        id='comp2',
                        placeholder='Select Name',
                        searchable=True,
                        options=names,
                        className='mb-3 dropdd'
                    )
                ]),
                dbc.Col([
                    dcc.Dropdown(
                        id='comp3',
                        placeholder='Select Category',
                        searchable=True,
                        options=[{'label':'Management Information Systems', 'value':'MIS'},
                                {'label':'Advance Computer Technologies', 'value':'ACT'},
                                {'label':'Major Project', 'value':'PROJECT'},
                                {'label':'General Proficiency', 'value':'GP'},
                                {'label':'Semester 1', 'value':'SEM 1'},
                                {'label':'Semester 2', 'value':'SEM 2'},
                                {'label':'Semester 3', 'value':'SEM 3'},
                                {'label':'Semester 4', 'value':'SEM 4'},
                                {'label':'Semester 5', 'value':'SEM 5'},
                                {'label':'Semester 6', 'value':'SEM 6'},
                                {'label':'Semester 6 Percentage', 'value':'PERCENTAGE'},
                                {'label':'Grand Total', 'value':'GRAND TOTAL'},
                                {'label':'Grand Percentage', 'value':'GRAND PERCENTAGE'}],
                        className='mb-3 dropdd'
                    )
                ]),
                dbc.Col([
                    dcc.Dropdown(
                        id='comp4',
                        placeholder='Select Category',
                        searchable=True,
                        options=[{'label':'Management Information Systems', 'value':'MIS'},
                                {'label':'Advance Computer Technologies', 'value':'ACT'},
                                {'label':'Major Project', 'value':'PROJECT'},
                                {'label':'General Proficiency', 'value':'GP'},
                                {'label':'Semester 1', 'value':'SEM 1'},
                                {'label':'Semester 2', 'value':'SEM 2'},
                                {'label':'Semester 3', 'value':'SEM 3'},
                                {'label':'Semester 4', 'value':'SEM 4'},
                                {'label':'Semester 5', 'value':'SEM 5'},
                                {'label':'Semester 6', 'value':'SEM 6'},
                                {'label':'Semester 6 Percentage', 'value':'PERCENTAGE'},
                                {'label':'Grand Total', 'value':'GRAND TOTAL'},
                                {'label':'Grand Percentage', 'value':'GRAND PERCENTAGE'}],
                        className='mb-3 dropdd'
                    )
                ]),
                dbc.Col([
                    dcc.Dropdown(
                        id='comp5',
                        placeholder='Select Category',
                        searchable=True,
                        options=[{'label':'Management Information Systems', 'value':'MIS'},
                                {'label':'Advance Computer Technologies', 'value':'ACT'},
                                {'label':'Major Project', 'value':'PROJECT'},
                                {'label':'General Proficiency', 'value':'GP'},
                                {'label':'Semester 1', 'value':'SEM 1'},
                                {'label':'Semester 2', 'value':'SEM 2'},
                                {'label':'Semester 3', 'value':'SEM 3'},
                                {'label':'Semester 4', 'value':'SEM 4'},
                                {'label':'Semester 5', 'value':'SEM 5'},
                                {'label':'Semester 6', 'value':'SEM 6'},
                                {'label':'Semester 6 Percentage', 'value':'PERCENTAGE'},
                                {'label':'Grand Total', 'value':'GRAND TOTAL'},
                                {'label':'Grand Percentage', 'value':'GRAND PERCENTAGE'}],
                        className='mb-3 dropdd'
                    )
                ])
            ],  className="col-md-2 mt-5")
        ]) 
    ], className="drop"),

    html.Br(),
    html.Br(),
    html.Div(['ALL ABOUT YOU!'],className='subtitle'),
    html.Br(),
    dbc.Container([
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(
                            id='sem6'
                        )
                    ], className='drop'),
                ],  className='graph drop'),
            ], className="col-md-10 mt-5 drop"),
                                    
            html.Br(),
            dbc.Row([
                dbc.Col([
                    dcc.Dropdown(
                        id='name3',
                        placeholder='Select Name',
                        searchable=True,
                        options=names,
                        className='mb-3 dropdd'
                    )
                ])
            ],  className="col-md-2 mt-5")
        ]) 
    ], className="drop"),
    
    html.Br(),
    html.Br(),
    html.Div(['PERSONAL EVALUATION'],className='subtitle'),
    html.Br(),
    dbc.Container([
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(
                            id='semestergraph'
                        )
                    ], className='drop'),
                ],  className='graph drop'),
            ], className="col-md-10 mt-5 drop"),
                                
            html.Br(),
            dbc.Row([
                dbc.Col([
                    dcc.Dropdown(
                        id='names',
                        placeholder='Select Name',
                        searchable=True,
                        options=names,
                        className='mb-3 dropdd'
                    )
                ])
            ],  className="col-md-2 mt-5")
        ])
    ], className="drop"),
                        
    html.Br(),
    html.Br(),
    html.Div(['3 YEARS V/S SEMESTER 6'],className='subtitle'),
    html.Br(),
    dbc.Container([
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(
                            id='grandgraph'
                        )
                    ], className='drop'),
                ],  className='graph drop'),
            ], className="col-md-10 mt-5 drop"),
                                    
            html.Br(),
            dbc.Row([
                dbc.Col([
                    dcc.Dropdown(
                        id='name',
                        placeholder='Select Name',
                        searchable=True,
                        options=names,
                        className='mb-3 dropdd'
                    )
                ])
            ],  className="col-md-2 mt-5")
        ]) 
    ], className="drop"),

    html.Br(),
    html.Br(),
    html.Div(['GRAND SCORE (3 YEARS)'],className='subtitle'),
    html.Br(),
    dbc.Container([
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(
                            id='grandttgraph'
                        )
                    ], className='drop'),
                ],  className='graph drop'),
            ], className="col-md-10 mt-5 drop"),
                                    
            html.Br(),
            dbc.Row([
                dbc.Col([
                    dcc.Dropdown(
                        id='name2',
                        placeholder='Select Name',
                        searchable=True,
                        options=names,
                        className='mb-3 dropdd'
                    )
                ])
            ],  className="col-md-2 mt-5")
        ]) 
    ], className="drop"),

    html.Br(),
    html.Br(),
    html.Div(['DETERMINE FREQUENCY OF DISTRIBUTED NUMBERS'],className='subtitle'),
    html.Br(),
    dbc.Container([
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(
                            id='3dgraph'
                        )
                    ], className='drop'),
                ],  className='graph drop'),
            ], className="col-md-10 mt-5 drop"),
                                    
            html.Br(),
            dbc.Row([
                dbc.Col([
                    dcc.Dropdown(
                        id='3d1dd',
                        placeholder='Select Category',
                        searchable=True,
                        options=[{'label':'Management Information Systems', 'value':'MIS'},
                                {'label':'Advance Computer Technologies', 'value':'ACT'},
                                {'label':'Major Project', 'value':'PROJECT'},
                                {'label':'General Proficiency', 'value':'GP'},
                                {'label':'Semester 1', 'value':'SEM 1'},
                                {'label':'Semester 2', 'value':'SEM 2'},
                                {'label':'Semester 3', 'value':'SEM 3'},
                                {'label':'Semester 4', 'value':'SEM 4'},
                                {'label':'Semester 5', 'value':'SEM 5'},
                                {'label':'Semester 6', 'value':'SEM 6'},
                                {'label':'Semester 6 Percentage', 'value':'PERCENTAGE'},
                                {'label':'Grand Total', 'value':'GRAND TOTAL'},
                                {'label':'Grand Percentage', 'value':'GRAND PERCENTAGE'}],
                        className='mb-3 dropdd'
                    )
                ]),
                dbc.Col([
                    dcc.Dropdown(
                        id='3d2dd',
                        placeholder='Select Category',
                        searchable=True,
                        options=[{'label':'Management Information Systems', 'value':'MIS'},
                                {'label':'Advance Computer Technologies', 'value':'ACT'},
                                {'label':'Major Project', 'value':'PROJECT'},
                                {'label':'General Proficiency', 'value':'GP'},
                                {'label':'Semester 1', 'value':'SEM 1'},
                                {'label':'Semester 2', 'value':'SEM 2'},
                                {'label':'Semester 3', 'value':'SEM 3'},
                                {'label':'Semester 4', 'value':'SEM 4'},
                                {'label':'Semester 5', 'value':'SEM 5'},
                                {'label':'Semester 6', 'value':'SEM 6'},
                                {'label':'Semester 6 Percentage', 'value':'PERCENTAGE'},
                                {'label':'Grand Total', 'value':'GRAND TOTAL'},
                                {'label':'Grand Percentage', 'value':'GRAND PERCENTAGE'}],
                        className='mb-3 dropdd'
                    )
                ]),
                dbc.Col([
                    dcc.Dropdown(
                        id='3d3dd',
                        placeholder='Select Category',
                        searchable=True,
                        options=[{'label':'Management Information Systems', 'value':'MIS'},
                                {'label':'Advance Computer Technologies', 'value':'ACT'},
                                {'label':'Major Project', 'value':'PROJECT'},
                                {'label':'General Proficiency', 'value':'GP'},
                                {'label':'Semester 1', 'value':'SEM 1'},
                                {'label':'Semester 2', 'value':'SEM 2'},
                                {'label':'Semester 3', 'value':'SEM 3'},
                                {'label':'Semester 4', 'value':'SEM 4'},
                                {'label':'Semester 5', 'value':'SEM 5'},
                                {'label':'Semester 6', 'value':'SEM 6'},
                                {'label':'Semester 6 Percentage', 'value':'PERCENTAGE'},
                                {'label':'Grand Total', 'value':'GRAND TOTAL'},
                                {'label':'Grand Percentage', 'value':'GRAND PERCENTAGE'}],
                        className='mb-3 dropdd'
                    )
                ])
            ],  className="col-md-2 mt-5")
        ]) 
    ], className="drop")])
], className="drop")

@callback(
    Output('overallgraph','figure'),
    [Input('categories', 'value'),
    Input('howmany', 'value'),
    Input('chart', 'value'),]
)
def sort(value,value2,value3):
    name=value if value else 'MIS'
    name2=name.upper()
    ranges=value2 if value2 else 20
    charttype=value3 if value3 else 'bar'
    new=result.sort_values(name2, ascending=False).head(ranges)
    if charttype=='line':
        fig = px.line(new, 
        x='Students', 
        y=name,
        height=600, 
        title=f'Top {ranges} {name2} Scorers')
    else:
        fig = px.bar(new, 
        x='Students', 
        y=name, 
        color=name, 
        height=600,  
        pattern_shape_sequence=['.','+','-','/','x','-',"\\"],
        title=f'Top {ranges} {name2} Scorers')
        fig.update_traces(textfont_size=9, textangle=0, textposition="outside", cliponaxis=True)
    return fig

@callback(
    Output('semestergraph','figure'),
    Input('names', 'value'),
)
def semester(value):
    name=value if value else 'Ali'
    name2=name.upper()
    new=result[result['Students'] == name]
    fig = px.bar(new,
            y=['SEM 1', 'SEM 2', 'SEM 3', 'SEM 4', 'SEM 5', 'SEM 6'],
            barmode='group',
            labels={'index':name2, 'value':'Marks Obtained'},
            title=f"{name2}'s All Semesters Evaluation",
            text_auto=True,
            pattern_shape_sequence=['-'])
    fig.update_traces(textfont_size=12, textangle=0, textposition="outside", cliponaxis=False)
    return fig

@callback(
    Output('grandgraph','figure'),
    Input('name', 'value'),
)
def semester(value):
    name=value if value else 'Ali'
    name2=name.upper()
    new=result[result['Students'] == name]
    fig = px.bar(new,
            x=['PERCENTAGE', 'GRAND PERCENTAGE'],
            barmode='group',
            labels={'variable':'Comparison','value':'Percentages Obtained'},
            title=f"{name2}'s 3 Years v/s Sem 6 Evaluation",
            text_auto=True,
            height=300,
            pattern_shape_sequence=['x'])
    fig.update_traces(textfont_size=12, textangle=0, textposition="outside", cliponaxis=False)
    return fig

@callback(
    Output('grandttgraph','figure'),
    Input('name2', 'value'),
)
def gt(value):
    name=value if value else 'Ali'
    name2=name.upper()
    new=result[result['Students'] == name]
    fig = px.bar(new,
            x=['GRAND TOTAL'],
            labels={'index':name, 'variable':' '},
            title=f"{name2}'s GRAND TOTAL",
            text_auto=True,
            height=250,
            pattern_shape_sequence=['/'])
    fig.update_traces(textfont_size=12, textangle=0, textposition="outside", cliponaxis=False)
    return fig

@callback(
    Output('resultdown', 'data'),
    Input('resultdownload', 'n_clicks'),
    prevent_initial_call=True,
)
def demodataset(n_clicks):
    return dcc.send_data_frame(result.to_csv, 'BCA 34.csv')

@callback(
    Output('sem6','figure'),
    Input('name3', 'value'),
)
def semester6(value):
    name=value if value else 'Ali'
    name2=name.upper()
    new=result[result['Students'] == name]
    fig = px.bar(new,
            x=['MIS', 'ACT', 'GP', 'PROJECT'],
            barmode='group',
            labels={'variable':'Subjects','value':'Marks Obtained','index':name2},
            title=f"{name2}'s Semester 6 Breakdown",
            text_auto=True,
            pattern_shape_sequence=['+'])
    fig.update_traces(textfont_size=12, textangle=0, textposition="outside", cliponaxis=False)
    return fig

@callback(
    Output('3dgraph','figure'),
    [Input('3d1dd', 'value'),
    Input('3d2dd', 'value'),
    Input('3d3dd', 'value'),]
)
def cluter(value,value2,value3):
    name=value if value else 'SEM 1'
    ranges=value2 if value2 else 'SEM 2'
    charttype=value3 if value3 else 'SEM 3'
    fig = px.scatter_3d(result,
            x=name,
            y=ranges,
            z=charttype,             
            color='Students', 
            height=700, 
            title=f'Student Density Identification')
    return fig

@callback(
    Output('compare','figure'),
    [Input('comp1', 'value'),
    Input('comp2', 'value'),
    Input('comp3', 'value'),
    Input('comp4', 'value'),
    Input('comp5', 'value')]
)
def cluster(value,value2,value3,value4,value5):
    name=str(value) if value else 'Durga'
    name2=str(value2) if value2 else 'Ali'
    subject=str(value3) if value3 else 'PROJECT'
    subject2=str(value4) if value4 else 'MIS'
    subject3=str(value5) if value5 else 'ACT'
    new=result.set_index('Students').loc[[name,name2]]
    fig=px.bar(new,
        x=[subject,subject2,subject3],
        barmode='group',
        text_auto=True,
        pattern_shape_sequence=['/'],
        labels={'value':'Marks Obtained','variable':'Category'},
        title=f'{name.upper()} and {name2.upper()} comparison for {subject,subject2,subject3.upper()}')
    fig.update_traces(textfont_size=12, textangle=0, textposition="outside", cliponaxis=False)
    return fig



app.layout = case


if __name__ == "__main__":
    app.run_server(debug=True)
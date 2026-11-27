"""Module 05 Final Part 02: all six tasks and both four-chart reports."""
from pathlib import Path
import argparse
import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, Input, Output

data=pd.read_csv(Path(__file__).parent/'data'/'automobile-sales.csv')
app=Dash(__name__)
app.layout=html.Div([
    html.H1('Automobile Sales Statistics Dashboard',style={'textAlign':'center','color':'#503D36','fontSize':24}),
    html.Div([html.Label('Select report type'),dcc.Dropdown(id='dropdown-statistics',
        options=[{'label':v,'value':v} for v in ['Yearly Statistics','Recession Period Statistics']],
        placeholder='Select a report type',value='Select Statistics',clearable=False)]),
    html.Div([html.Label('Select year'),dcc.Dropdown(id='select-year',
        options=[{'label':str(i),'value':int(i)} for i in sorted(data.Year.unique())],
        placeholder='Select-year',value='Select-year',disabled=True,clearable=False)]),
    html.Div(id='output-container',className='chart-grid',style={'display':'flex','flexDirection':'column'}),
],style={'fontFamily':'Arial','padding':'20px'})

@app.callback(Output('select-year','disabled'),Input('dropdown-statistics','value'))
def update_input_container(selected_statistics):
    # disabled=False enables the dropdown; the earlier prose in the handout reverses these meanings.
    return selected_statistics != 'Yearly Statistics'

def make_figures(selected_statistics,input_year):
    if selected_statistics=='Recession Period Statistics':
        rec=data[data['Recession']==1]
        annual=rec.groupby('Year',as_index=False)['Automobile_Sales'].mean()
        vehicles=rec.groupby('Vehicle_Type',as_index=False)['Automobile_Sales'].mean()
        ads=rec.groupby('Vehicle_Type',as_index=False)['Advertising_Expenditure'].sum()
        unemployment=rec.groupby(['unemployment_rate','Vehicle_Type'],as_index=False)['Automobile_Sales'].mean()
        return [
            px.line(annual,x='Year',y='Automobile_Sales',title='Average Automobile Sales during Recessions'),
            px.bar(vehicles,x='Vehicle_Type',y='Automobile_Sales',title='Average Vehicles Sold by Vehicle Type'),
            px.pie(ads,values='Advertising_Expenditure',names='Vehicle_Type',title='Advertising Expenditure Share during Recessions'),
            px.bar(unemployment,x='unemployment_rate',y='Automobile_Sales',color='Vehicle_Type',barmode='group',
                labels={'unemployment_rate':'Unemployment rate (%)','Automobile_Sales':'Average automobile sales'},
                title='Effect of Unemployment Rate on Vehicle Type and Sales'),
        ]
    if selected_statistics=='Yearly Statistics' and input_year in data.Year.values:
        year=data[data['Year']==int(input_year)]
        annual=data.groupby('Year',as_index=False)['Automobile_Sales'].mean()
        # Month is an English abbreviation in the CSV; alphabetical grouping is not chronological.
        month_order=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
        monthly=(year.groupby('Month')['Automobile_Sales'].sum()
                 .reindex(month_order).dropna().rename_axis('Month').reset_index())
        vehicles=year.groupby('Vehicle_Type',as_index=False)['Automobile_Sales'].mean()
        ads=year.groupby('Vehicle_Type',as_index=False)['Advertising_Expenditure'].sum()
        return [
            px.line(annual,x='Year',y='Automobile_Sales',title='Average Yearly Automobile Sales: Whole Period'),
            px.line(monthly,x='Month',y='Automobile_Sales',title=f'Total Monthly Automobile Sales: {input_year}'),
            px.bar(vehicles,x='Vehicle_Type',y='Automobile_Sales',title=f'Average Vehicles Sold by Vehicle Type: {input_year}'),
            px.pie(ads,values='Advertising_Expenditure',names='Vehicle_Type',title=f'Total Advertising Expenditure by Vehicle Type: {input_year}'),
        ]
    return []

@app.callback(Output('output-container','children'),[Input('dropdown-statistics','value'),Input('select-year','value')])
def update_output_container(selected_statistics,input_year):
    figures=make_figures(selected_statistics,input_year)
    if not figures:
        return html.P('Select a report type and, for yearly statistics, a year.')
    charts=[]
    for fig in figures:
        fig.update_layout(height=430,title_font_size=14,margin={'l':55,'r':20,'t':65,'b':70},legend_font_size=10)
        charts.append(html.Div(dcc.Graph(figure=fig),style={'width':'50%','minWidth':0}))
    return [html.Div(charts[:2],style={'display':'flex'}),html.Div(charts[2:],style={'display':'flex'})]

if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--port',type=int,default=8057)
    app.run(host='127.0.0.1',port=p.parse_args().port,debug=False)

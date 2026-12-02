import plotly.express as px
from utils import *

def get_map(df):
    fig = px.scatter_map(
        df,
        lat = 'latitude',
        lon = 'longitude',
        color='median_house_value',
        color_continuous_scale='jet',
        size='population',
        opacity=0.4,
        zoom=5,
        center={'lat': 37, 'lon' : -121},
        title='California Housing',
        map_style='carto-positron', 
        labels=create_labels(df)
    )

    fig.update_layout(
        height = 700,
        margin = {
            'b' : 0,
            'l' : 0,
            'r' : 0
        }
    )
    return fig

def get_scatter(
        df, 
        x_col, 
        y_col,
        size = None,
    ):
    fig = px.scatter(
        df, 
        x = x_col,
        y = y_col,
        labels=create_labels(df), 
        opacity=0.5,
        size = size if size is not None else None,
        title = f'{to_title(x_col)}    vs    {to_title(y_col)}'
    )
    return fig

def get_histogram(df, x_col):
    fig = px.histogram(
        df, 
        x = x_col,
        nbins=100,
        labels=create_labels(df), 
        title = f'{to_title(x_col)} Histogram'
    )
    return fig

def get_correlations(df):
    corr_matrix = df.select_dtypes(include=['number']).corr()
    fig = px.imshow(
        corr_matrix,
        origin = 'lower',
        text_auto = ".2f",
        aspect = 'auto',
        color_continuous_scale = 'RdBu'
    )
    return fig
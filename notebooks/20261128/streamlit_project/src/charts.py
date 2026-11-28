import plotly.express as px

def get_map(df):
    fig = px.scatter_map(
        df,
        lat = 'latitude',
        lon = 'longitude',
        zoom=4,
        size='population',
        opacity=0.4,
        color='median_house_value',
        color_continuous_scale='jet',
        title='California Housing'
    )
    return fig
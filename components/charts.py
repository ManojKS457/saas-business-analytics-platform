import plotly.express as px


def line_chart(data_frame, x, y, title, color=None):
    if color:
        fig = px.line(data_frame, x=x, y=y, color=color, title=title, markers=True)
    else:
        fig = px.line(data_frame, x=x, y=y, title=title, markers=True)
    fig.update_layout(margin=dict(l=0, r=0, t=35, b=0), template="plotly_dark")
    return fig


def bar_chart(data_frame, x, y, title, orientation="v"):
    fig = px.bar(data_frame, x=x, y=y, title=title, orientation=orientation, text_auto=True)
    fig.update_layout(margin=dict(l=0, r=0, t=35, b=0), template="plotly_dark")
    return fig


def pie_chart(data_frame, names, values, title):
    fig = px.pie(data_frame, names=names, values=values, title=title, hole=0.45)
    fig.update_layout(margin=dict(l=0, r=0, t=35, b=0), template="plotly_dark")
    return fig

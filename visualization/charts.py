import plotly.express as px
import plotly.graph_objects as go


PLOT_TEMPLATE = "plotly_white"


def line_chart(df, x, y, title, color="#758875"):
    fig = px.line(df, x=x, y=y, title=title, template=PLOT_TEMPLATE, color_discrete_sequence=[color])
    fig.update_layout(paper_bgcolor="white", plot_bgcolor="white", margin=dict(l=20, r=20, t=55, b=20))
    return fig


def bar_chart(df, x, y, title, color="#758875"):
    fig = px.bar(df, x=x, y=y, title=title, template=PLOT_TEMPLATE, color_discrete_sequence=[color])
    fig.update_layout(paper_bgcolor="white", plot_bgcolor="white", margin=dict(l=20, r=20, t=55, b=20))
    return fig

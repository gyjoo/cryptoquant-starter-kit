import pandas as pd
import plotly.graph_objects as go


def equity_curve(backtest: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=backtest.index, y=backtest["equity"], name="Strategy equity"))
    fig.update_layout(
        template="plotly_white",
        title="Strategy Equity Curve",
        xaxis_title="Date",
        yaxis_title="Equity",
    )
    return fig


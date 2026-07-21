import plotly.graph_objects as go
import streamlit as st


def show_gauge(probability):

    probability = probability * 100

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=probability,
            number={
                "suffix": "%",
                "font": {"size": 40}
            },
            title={
                "text": "Probability of Default",
                "font": {"size": 24}
            },
            gauge={
                "axis": {
                    "range": [0, 100]
                },
                "bar": {
                    "thickness": 0.35
                },
                "steps": [
                    {
                        "range": [0, 30],
                        "color": "#2ecc71"
                    },
                    {
                        "range": [30, 70],
                        "color": "#f1c40f"
                    },
                    {
                        "range": [70, 100],
                        "color": "#e74c3c"
                    }
                ],
                "threshold": {
                    "line": {
                        "color": "black",
                        "width": 5
                    },
                    "thickness": 0.8,
                    "value": probability
                }
            }
        )
    )

    fig.update_layout(
        height=350,
        margin=dict(l=20, r=20, t=70, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
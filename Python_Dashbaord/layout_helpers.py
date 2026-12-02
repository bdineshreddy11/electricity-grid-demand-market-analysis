def format_chart(fig, title_text, height=345):
    fig.update_layout(
        template="plotly_white",
        height=height,
        transition=dict(duration=450, easing="cubic-in-out"),
        title=dict(
            text=f"<b>{title_text}</b>",
            x=0.01,
            xanchor="left",
            font=dict(size=13.5, color="#0f2942", family="Inter, sans-serif")
        ),
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255,255,255,0)",
        font=dict(family="Inter, sans-serif", color="#334155", size=11),
        margin=dict(l=18, r=18, t=44, b=26),
        hoverlabel=dict(bgcolor="#0f2942", font_color="#ffffff"),
        xaxis=dict(showgrid=False, linecolor="#cbd5e1", tickfont=dict(size=10)),
        yaxis=dict(showgrid=True, gridcolor="#f1f5f9", linecolor="#cbd5e1", tickfont=dict(size=10)),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(size=10.5)
        )
    )
    return fig
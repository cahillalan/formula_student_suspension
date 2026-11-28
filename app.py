from turtledemo.clock import jump

import streamlit as st
import math
import matplotlib.pyplot as plt
import plotly.graph_objects as go


st.title("Formula Student")
st.write("Testing application")
st.set_page_config(layout="wide")
col1, col2, col3 = st.columns([1,1,3])


with col1:
    st.header("Upper Ball Joint")
    xu = st.slider("X Coordinate Upper", -5.0, 25.0, 10.0,step = 0.1)
    yu = st.slider("Y Coordinate Upper", -5.0, 25.0, 10.0,step = 0.1)
    zu = st.slider("Z Coordinate Upper", -5.0, 25.0, 10.0,step = 0.1)

with col2:
    st.header("Lower Ball Joint")
    xl = st.slider("X Coordinate Lower", -5.0, 25.0, 10.0,step = 0.1)
    yl = st.slider("Y Coordinate Lower", -5.0, 25.0, 10.0,step = 0.1)
    zl = st.slider("Z Coordinate Lower", -5.0, 25.0, 10.0,step = 0.1)

with col3:
    st.header("3D Suspension Geometry")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter3d(
            x=[xl, xu],
            y=[yl, yu],
            z=[zl, zu],
            mode="lines+markers+text",
            text=["Lower Ball Joint", "Upper Ball Joint"],
            textposition="top center",
            name="Steering Axis",
            line=dict(color="blue", width=6),
            marker=dict(size=5, color="blue")
        )
    )
    fig.add_trace(
        go.Scatter3d(
            x=[xl, xl],
            y=[yl, yl],
            z=[zl, zu],
            mode="lines",
            name="Vertical Reference",
            line=dict(
                color="grey",
                width=4,
                dash="dash"
            )
        )
    )
    fig.update_layout(
        scene=dict(
            xaxis_title="X Coordinate (mm)",
            yaxis_title="Y Coordinate (mm)",
            zaxis_title="Z Coordinate (mm)",

            xaxis=dict(range=[-5, 30]),
            yaxis=dict(range=[-5, 30]),
            zaxis=dict(range=[-5, 30]),

            aspectmode="cube"
        ),

        height=600
    )
    fig.update_layout(uirevision="constant")
    st.plotly_chart(fig, key="suspension_3d")


st.write("Upper coordinates:", xu, yu, zu)
st.write("Lower coordinates:", xl, yl, zl)

## MATHS
dx = xl - xu
dz = zu - zl
dy = yl - yu

st.header("Suspension Results")

dx = xl - xu
dy = yl - yu
dz = zu - zl
CASTER_MIN = 4
CASTER_MAX = 8

KPI_MIN = 5
KPI_MAX = 10
if dz > 0:

    caster = math.degrees(math.atan2(dx, dz))
    kpi = math.degrees(math.atan2(dy, dz))
    caster_valid = CASTER_MIN <= caster <= CASTER_MAX
    kpi_valid = KPI_MIN <= kpi <= KPI_MAX
    result1, result2 = st.columns(2)

    with result1:
        st.metric("Caster Angle", f"{caster:.2f}°")

        if caster_valid:
            st.success("Within target range")
        else:
            st.warning("Outside target range")

    with result2:
        st.metric("KPI Angle", f"{kpi:.2f}°")

        if kpi_valid:
            st.success("Within target range")
        else:
            st.warning("Outside target range")



else:
    st.error("Upper ball joint must be above lower ball joint")

st.header("Suspension Visualisation")
plot1, plot2 = st.columns(2)

with plot1:
    fig, ax = plt.subplots()

    ax.plot([xl, xu], [zl, zu], marker="o")
    ax.annotate("Upper", (xu, zu))
    ax.annotate("Lower", (xl, zl))
    ax.set_xlabel("X Coordinate (mm)")
    ax.set_ylabel("Z Coordinate (mm)")
    ax.set_title("Caster - Side View")

    ax.grid(True)
    ax.set_aspect("equal")

    st.pyplot(fig)

    plt.close(fig)

with plot2:
    st.header("KPI Visualisation")

    fig1, ax1 = plt.subplots()
    ax1.annotate("Upper", (yu, zu))
    ax1.annotate("Lower", (yl, zl))
    ax1.plot([yl, yu], [zl, zu], marker="o")

    ax1.set_xlabel("X Coordinate (mm)")
    ax1.set_ylabel("Y Coordinate (mm)")
    ax1.set_title("KPI - Side View")

    ax1.grid(True)
    ax1.set_aspect("equal")

    st.pyplot(fig1)

    plt.close(fig1)



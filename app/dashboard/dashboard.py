# import streamlit as st
# import requests
# import pandas as pd
# from streamlit_autorefresh import st_autorefresh

# st.set_page_config(page_title="Ambient Intelligence Hub", layout="wide")
# st.title("Ambient Intelligence Hub Dashboard")
# st.caption("Live smart-home style ambient sensor monitoring")

# # Auto-refresh every 5 seconds
# st_autorefresh(interval=5000, key="ambient_refresh")

# try:
#     response = requests.get("http://127.0.0.1:8000/readings", timeout=10)

#     if response.status_code == 200:
#         data = response.json()

#         if data:
#             df = pd.DataFrame(data)

#             # Sort so charts flow correctly over time
#             if "id" in df.columns:
#                 df = df.sort_values("id")

#             st.subheader("Latest Sensor Readings")
#             st.dataframe(df, use_container_width=True)

#             # Show latest overall metrics
#             latest = df.iloc[-1]
#             m1, m2, m3, m4 = st.columns(4)
#             m1.metric("Latest Room", str(latest.get("room", "N/A")))
#             m2.metric("Temperature", f"{latest.get('temperature', 'N/A')} °C")
#             m3.metric("Humidity", f"{latest.get('humidity', 'N/A')} %")
#             m4.metric("Air Quality", f"{latest.get('air_quality', 'N/A')}")

#             st.subheader("Overall Trends")

#             if "timestamp" in df.columns and "temperature" in df.columns:
#                 temp_df = df[["timestamp", "temperature"]].copy()
#                 temp_df["timestamp"] = pd.to_datetime(temp_df["timestamp"])
#                 temp_df = temp_df.set_index("timestamp")
#                 st.line_chart(temp_df["temperature"])

#             if "timestamp" in df.columns and "humidity" in df.columns:
#                 hum_df = df[["timestamp", "humidity"]].copy()
#                 hum_df["timestamp"] = pd.to_datetime(hum_df["timestamp"])
#                 hum_df = hum_df.set_index("timestamp")
#                 st.line_chart(hum_df["humidity"])

#             # Room-wise monitoring
#             if "room" in df.columns:
#                 st.subheader("Room-wise Monitoring")

#                 rooms = sorted(df["room"].dropna().unique())
#                 selected_room = st.selectbox("Select a room", rooms)

#                 room_df = df[df["room"] == selected_room].copy()

#                 if not room_df.empty:
#                     room_latest = room_df.iloc[-1]

#                     r1, r2, r3, r4 = st.columns(4)
#                     r1.metric("Room", selected_room)
#                     r2.metric("Temperature", f"{room_latest.get('temperature', 'N/A')} °C")
#                     r3.metric("Humidity", f"{room_latest.get('humidity', 'N/A')} %")
#                     r4.metric("Motion", "Yes" if room_latest.get("motion", 0) else "No")

#                     if "timestamp" in room_df.columns and "temperature" in room_df.columns:
#                         room_temp_df = room_df[["timestamp", "temperature"]].copy()
#                         room_temp_df["timestamp"] = pd.to_datetime(room_temp_df["timestamp"])
#                         room_temp_df = room_temp_df.set_index("timestamp")
#                         st.subheader(f"{selected_room} Temperature Trend")
#                         st.line_chart(room_temp_df["temperature"])

#                     if "timestamp" in room_df.columns and "humidity" in room_df.columns:
#                         room_hum_df = room_df[["timestamp", "humidity"]].copy()
#                         room_hum_df["timestamp"] = pd.to_datetime(room_hum_df["timestamp"])
#                         room_hum_df = room_hum_df.set_index("timestamp")
#                         st.subheader(f"{selected_room} Humidity Trend")
#                         st.line_chart(room_hum_df["humidity"])

#         else:
#             st.info("No sensor data available yet. Run the simulator first.")

#     else:
#         st.error(f"API returned status code {response.status_code}")

# except Exception as e:
#     st.error(f"Could not connect to API: {e}")


#### Day 3 ############

# import streamlit as st
# import requests
# import pandas as pd
# from streamlit_autorefresh import st_autorefresh

# st.set_page_config(page_title="Ambient Intelligence Hub", layout="wide")
# st.title("Ambient Intelligence Hub Dashboard")
# st.caption("Live smart-home style ambient sensor monitoring with alerts")

# # Auto-refresh every 5 seconds
# st_autorefresh(interval=5000, key="ambient_refresh")

# # =========================
# # Alerts Section
# # =========================
# st.subheader("Active Alerts")

# try:
#     alerts_response = requests.get("http://127.0.0.1:8000/alerts", timeout=10)

#     if alerts_response.status_code == 200:
#         alerts_data = alerts_response.json()

#         if alerts_data:
#             alerts_df = pd.DataFrame(alerts_data)
#             st.dataframe(alerts_df, use_container_width=True)
#         else:
#             st.success("No alerts detected right now.")
#     else:
#         st.error(f"Could not load alerts. Status code: {alerts_response.status_code}")

# except Exception as e:
#     st.error(f"Error loading alerts: {e}")

# st.markdown("---")

# # =========================
# # Sensor Readings Section
# # =========================
# try:
#     response = requests.get("http://127.0.0.1:8000/readings", timeout=10)

#     if response.status_code == 200:
#         data = response.json()

#         if data:
#             df = pd.DataFrame(data)

#             if "id" in df.columns:
#                 df = df.sort_values("id")

#             st.subheader("Latest Sensor Readings")
#             st.dataframe(df, use_container_width=True)

#             latest = df.iloc[-1]
#             m1, m2, m3, m4 = st.columns(4)
#             m1.metric("Latest Room", str(latest.get("room", "N/A")))
#             m2.metric("Temperature", f"{latest.get('temperature', 'N/A')} °C")
#             m3.metric("Humidity", f"{latest.get('humidity', 'N/A')} %")
#             m4.metric("Air Quality", f"{latest.get('air_quality', 'N/A')}")

#             st.subheader("Overall Trends")

#             if "timestamp" in df.columns and "temperature" in df.columns:
#                 temp_df = df[["timestamp", "temperature"]].copy()
#                 temp_df["timestamp"] = pd.to_datetime(temp_df["timestamp"])
#                 temp_df = temp_df.set_index("timestamp")
#                 st.line_chart(temp_df["temperature"])

#             if "timestamp" in df.columns and "humidity" in df.columns:
#                 hum_df = df[["timestamp", "humidity"]].copy()
#                 hum_df["timestamp"] = pd.to_datetime(hum_df["timestamp"])
#                 hum_df = hum_df.set_index("timestamp")
#                 st.line_chart(hum_df["humidity"])

#             if "room" in df.columns:
#                 st.subheader("Room-wise Monitoring")

#                 rooms = sorted(df["room"].dropna().unique())
#                 selected_room = st.selectbox("Select a room", rooms)

#                 room_df = df[df["room"] == selected_room].copy()

#                 if not room_df.empty:
#                     room_latest = room_df.iloc[-1]

#                     r1, r2, r3, r4 = st.columns(4)
#                     r1.metric("Room", selected_room)
#                     r2.metric("Temperature", f"{room_latest.get('temperature', 'N/A')} °C")
#                     r3.metric("Humidity", f"{room_latest.get('humidity', 'N/A')} %")
#                     r4.metric("Motion", "Yes" if room_latest.get("motion", 0) else "No")

#                     if "timestamp" in room_df.columns and "temperature" in room_df.columns:
#                         room_temp_df = room_df[["timestamp", "temperature"]].copy()
#                         room_temp_df["timestamp"] = pd.to_datetime(room_temp_df["timestamp"])
#                         room_temp_df = room_temp_df.set_index("timestamp")
#                         st.subheader(f"{selected_room} Temperature Trend")
#                         st.line_chart(room_temp_df["temperature"])

#                     if "timestamp" in room_df.columns and "humidity" in room_df.columns:
#                         room_hum_df = room_df[["timestamp", "humidity"]].copy()
#                         room_hum_df["timestamp"] = pd.to_datetime(room_hum_df["timestamp"])
#                         room_hum_df = room_hum_df.set_index("timestamp")
#                         st.subheader(f"{selected_room} Humidity Trend")
#                         st.line_chart(room_hum_df["humidity"])

#         else:
#             st.info("No sensor data available yet. Run the simulator first.")

#     else:
#         st.error(f"API returned status code {response.status_code}")

# except Exception as e:
#     st.error(f"Could not connect to API: {e}")



## Day 4 ####


# import streamlit as st
# import requests
# import pandas as pd
# from streamlit_autorefresh import st_autorefresh
# from datetime import datetime, timezone

# st.set_page_config(page_title="Ambient Intelligence Hub", layout="wide")
# st.title("Ambient Intelligence Hub Dashboard")
# st.caption("Live smart-home style ambient sensor monitoring with intelligence")

# st_autorefresh(interval=5000, key="ambient_refresh")


# def calculate_room_health(latest_row):
#     score = 100

#     if latest_row["temperature"] > 28:
#         score -= 20
#     if latest_row["humidity"] > 60:
#         score -= 15
#     if latest_row["air_quality"] > 70:
#         score -= 30
#     if not latest_row["motion"]:
#         score -= 5

#     return max(score, 0)


# def device_status(timestamp_str):
#     ts = pd.to_datetime(timestamp_str, utc=True)
#     now = datetime.now(timezone.utc)
#     seconds_diff = (now - ts.to_pydatetime()).total_seconds()

#     if seconds_diff <= 15:
#         return "ACTIVE"
#     return "STALE"


# # Load alerts
# alerts_df = pd.DataFrame()
# try:
#     alerts_response = requests.get("http://127.0.0.1:8000/alerts", timeout=10)
#     if alerts_response.status_code == 200:
#         alerts_data = alerts_response.json()
#         if alerts_data:
#             alerts_df = pd.DataFrame(alerts_data)
# except Exception as e:
#     st.error(f"Error loading alerts: {e}")

# # Load readings
# try:
#     response = requests.get("http://127.0.0.1:8000/readings", timeout=10)

#     if response.status_code == 200:
#         data = response.json()

#         if data:
#             df = pd.DataFrame(data)

#             if "id" in df.columns:
#                 df = df.sort_values("id")

#             df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

#             # Latest record per room
#             latest_per_room = (
#                 df.sort_values("timestamp")
#                 .groupby("room", as_index=False)
#                 .tail(1)
#                 .copy()
#             )

#             latest_per_room["health_score"] = latest_per_room.apply(calculate_room_health, axis=1)
#             latest_per_room["device_status"] = latest_per_room["timestamp"].astype(str).apply(device_status)

#             # Summary metrics
#             total_readings = len(df)
#             total_alerts = len(alerts_df)
#             critical_alerts = 0
#             if not alerts_df.empty and "severity" in alerts_df.columns:
#                 critical_alerts = (alerts_df["severity"] == "critical").sum()

#             best_room = latest_per_room.sort_values("health_score", ascending=False).iloc[0]["room"]
#             worst_room = latest_per_room.sort_values("health_score", ascending=True).iloc[0]["room"]

#             st.subheader("Environment Summary")
#             a, b, c, d = st.columns(4)
#             a.metric("Total Readings", total_readings)
#             b.metric("Total Alerts", total_alerts)
#             c.metric("Critical Alerts", int(critical_alerts))
#             d.metric("Worst Room", worst_room)

#             st.markdown("---")

#             # Alerts section
#             st.subheader("Recent Alerts")
#             if not alerts_df.empty:
#                 st.dataframe(alerts_df, use_container_width=True)
#             else:
#                 st.success("No alerts detected right now.")

#             st.markdown("---")

#             # Room intelligence section
#             st.subheader("Room Intelligence")
#             intelligence_df = latest_per_room[
#                 ["device_id", "room", "temperature", "humidity", "air_quality", "motion", "health_score", "device_status"]
#             ].sort_values("health_score", ascending=True)

#             st.dataframe(intelligence_df, use_container_width=True)

#             st.markdown("---")

#             # Device status cards
#             st.subheader("Device Status")
#             cols = st.columns(len(latest_per_room))
#             for idx, (_, row) in enumerate(latest_per_room.iterrows()):
#                 with cols[idx]:
#                     st.metric(row["room"], row["device_status"])
#                     st.caption(f"Health Score: {row['health_score']}")

#             st.markdown("---")

#             # Raw readings and charts
#             st.subheader("Latest Sensor Readings")
#             st.dataframe(df.sort_values("timestamp", ascending=False), use_container_width=True)

#             st.subheader("Overall Trends")
#             st.line_chart(df.set_index("timestamp")["temperature"])
#             st.line_chart(df.set_index("timestamp")["humidity"])

#             # Room-wise view
#             st.subheader("Room-wise Monitoring")
#             rooms = sorted(df["room"].dropna().unique())
#             selected_room = st.selectbox("Select a room", rooms)

#             room_df = df[df["room"] == selected_room].copy()

#             if not room_df.empty:
#                 room_latest = room_df.sort_values("timestamp").iloc[-1]

#                 r1, r2, r3, r4 = st.columns(4)
#                 r1.metric("Room", selected_room)
#                 r2.metric("Temperature", f"{room_latest['temperature']} °C")
#                 r3.metric("Humidity", f"{room_latest['humidity']} %")
#                 r4.metric("Motion", "Yes" if room_latest["motion"] else "No")

#                 st.subheader(f"{selected_room} Temperature Trend")
#                 st.line_chart(room_df.set_index("timestamp")["temperature"])

#                 st.subheader(f"{selected_room} Humidity Trend")
#                 st.line_chart(room_df.set_index("timestamp")["humidity"])
#         else:
#             st.info("No sensor data available yet. Run the simulator first.")
#     else:
#         st.error(f"API returned status code {response.status_code}")

# except Exception as e:
#     st.error(f"Could not connect to API: {e}")


### Day 5 ###

import streamlit as st
import requests
import pandas as pd
from streamlit_autorefresh import st_autorefresh
from datetime import datetime, timezone

st.set_page_config(page_title="Ambient Intelligence Hub", layout="wide")
st.title("Ambient Intelligence Hub Dashboard")
st.caption("Live smart-home style ambient sensor monitoring with intelligence")

st_autorefresh(interval=5000, key="ambient_refresh")


def calculate_room_health(latest_row):
    score = 100

    if latest_row["temperature"] > 28:
        score -= 20
    if latest_row["humidity"] > 60:
        score -= 15
    if latest_row["air_quality"] > 70:
        score -= 30
    if not latest_row["motion"]:
        score -= 5

    return max(score, 0)


def device_status(timestamp_str):
    ts = pd.to_datetime(timestamp_str, utc=True)
    now = datetime.now(timezone.utc)
    seconds_diff = (now - ts.to_pydatetime()).total_seconds()

    if seconds_diff <= 15:
        return "ACTIVE"
    return "STALE"


def overall_risk_status(alerts_df):
    if alerts_df.empty:
        return "NORMAL"

    if "severity" in alerts_df.columns:
        critical_count = (alerts_df["severity"] == "critical").sum()
        warning_count = (alerts_df["severity"] == "warning").sum()

        if critical_count >= 1:
            return "CRITICAL"
        if warning_count >= 2:
            return "WARNING"

    return "NORMAL"


def generate_ai_insights(latest_per_room, alerts_df):
    insights = []

    if latest_per_room.empty:
        return ["No sensor intelligence available yet."]

    for _, row in latest_per_room.iterrows():
        room = row["room"]

        if row["air_quality"] > 70:
            insights.append(f"{room} is experiencing poor air quality and may need attention.")

        if row["temperature"] > 28:
            insights.append(f"{room} is warmer than expected based on the latest reading.")

        if row["humidity"] > 60:
            insights.append(f"{room} has elevated humidity levels.")

        if not row["motion"]:
            insights.append(f"{room} currently shows no motion activity.")

    if not alerts_df.empty and "severity" in alerts_df.columns:
        critical_count = (alerts_df["severity"] == "critical").sum()
        if critical_count > 0:
            insights.append(f"The home currently has {critical_count} critical alert(s) requiring attention.")

    # Remove duplicates while preserving order
    seen = set()
    unique_insights = []
    for item in insights:
        if item not in seen:
            unique_insights.append(item)
            seen.add(item)

    if not unique_insights:
        unique_insights.append("All monitored rooms appear stable based on the latest readings.")

    return unique_insights


# Load alerts
alerts_df = pd.DataFrame()
try:
    alerts_response = requests.get("http://127.0.0.1:8000/alerts", timeout=10)
    if alerts_response.status_code == 200:
        alerts_data = alerts_response.json()
        if alerts_data:
            alerts_df = pd.DataFrame(alerts_data)
except Exception as e:
    st.error(f"Error loading alerts: {e}")

# Load readings
try:
    response = requests.get("http://127.0.0.1:8000/readings", timeout=10)

    if response.status_code == 200:
        data = response.json()

        if data:
            df = pd.DataFrame(data)

            if "id" in df.columns:
                df = df.sort_values("id")

            df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

            latest_per_room = (
                df.sort_values("timestamp")
                .groupby("room", as_index=False)
                .tail(1)
                .copy()
            )

            latest_per_room["health_score"] = latest_per_room.apply(calculate_room_health, axis=1)
            latest_per_room["device_status"] = latest_per_room["timestamp"].astype(str).apply(device_status)

            total_readings = len(df)
            total_alerts = len(alerts_df)
            critical_alerts = 0
            if not alerts_df.empty and "severity" in alerts_df.columns:
                critical_alerts = (alerts_df["severity"] == "critical").sum()

            best_room = latest_per_room.sort_values("health_score", ascending=False).iloc[0]["room"]
            worst_room = latest_per_room.sort_values("health_score", ascending=True).iloc[0]["room"]
            home_risk = overall_risk_status(alerts_df)
            ai_insights = generate_ai_insights(latest_per_room, alerts_df)

            st.subheader("Environment Summary")
            a, b, c, d, e = st.columns(5)
            a.metric("Total Readings", total_readings)
            b.metric("Total Alerts", total_alerts)
            c.metric("Critical Alerts", int(critical_alerts))
            d.metric("Best Room", best_room)
            e.metric("Home Risk", home_risk)

            st.markdown("---")

            st.subheader("AI-Style Insights")
            for insight in ai_insights:
                st.write(f"• {insight}")

            st.markdown("---")

            st.subheader("Recent Alerts")
            if not alerts_df.empty:
                st.dataframe(alerts_df, use_container_width=True)
            else:
                st.success("No alerts detected right now.")

            st.markdown("---")

            st.subheader("Room Intelligence")
            intelligence_df = latest_per_room[
                ["device_id", "room", "temperature", "humidity", "air_quality", "motion", "health_score", "device_status"]
            ].sort_values("health_score", ascending=True)

            st.dataframe(intelligence_df, use_container_width=True)

            st.markdown("---")

            st.subheader("Device Status")
            cols = st.columns(len(latest_per_room))
            for idx, (_, row) in enumerate(latest_per_room.iterrows()):
                with cols[idx]:
                    st.metric(row["room"], row["device_status"])
                    st.caption(f"Health Score: {row['health_score']}")

            st.markdown("---")

            st.subheader("Latest Sensor Readings")
            st.dataframe(df.sort_values("timestamp", ascending=False), use_container_width=True)

            st.subheader("Overall Trends")
            st.line_chart(df.set_index("timestamp")["temperature"])
            st.line_chart(df.set_index("timestamp")["humidity"])

            st.subheader("Room-wise Monitoring")
            rooms = sorted(df["room"].dropna().unique())
            selected_room = st.selectbox("Select a room", rooms)

            room_df = df[df["room"] == selected_room].copy()

            if not room_df.empty:
                room_latest = room_df.sort_values("timestamp").iloc[-1]

                r1, r2, r3, r4 = st.columns(4)
                r1.metric("Room", selected_room)
                r2.metric("Temperature", f"{room_latest['temperature']} °C")
                r3.metric("Humidity", f"{room_latest['humidity']} %")
                r4.metric("Motion", "Yes" if room_latest["motion"] else "No")

                st.subheader(f"{selected_room} Temperature Trend")
                st.line_chart(room_df.set_index("timestamp")["temperature"])

                st.subheader(f"{selected_room} Humidity Trend")
                st.line_chart(room_df.set_index("timestamp")["humidity"])
        else:
            st.info("No sensor data available yet. Run the simulator first.")
    else:
        st.error(f"API returned status code {response.status_code}")

except Exception as e:
    st.error(f"Could not connect to API: {e}")

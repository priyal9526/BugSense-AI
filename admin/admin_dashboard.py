
import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path
import sys


# =====================================
# STEP 1: DATABASE CONNECTION
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))

from database.database import get_connection


# =====================================
# STEP 2: ADMIN DASHBOARD FUNCTION
# =====================================

def show_admin_dashboard():

    st.title("🛠️ BugSense AI - Admin Dashboard")

    st.write(
        "Monitor users, Python errors and system analytics."
    )

    st.divider()

    connection = get_connection()

    try:

        # =====================================
        # STEP 3: TOTAL USERS
        # =====================================

        total_users = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM users",
            connection
        )["total"][0]

        # =====================================
        # STEP 4: TOTAL ERRORS
        # =====================================

        total_errors = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM error_history",
            connection
        )["total"][0]

        # =====================================
        # STEP 5: ERROR TYPE COUNT
        # =====================================

        error_types = pd.read_sql_query("""
            SELECT error_type, COUNT(*) AS total
            FROM error_history
            GROUP BY error_type
            ORDER BY total DESC
        """, connection)

        # =====================================
        # STEP 6: RECENT ERROR HISTORY
        # =====================================

        recent_errors = pd.read_sql_query("""
            SELECT
                error_id,
                user_id,
                error_message,
                error_type,
                predicted_error,
                confidence,
                created_at
            FROM error_history
            ORDER BY created_at DESC
            LIMIT 10
        """, connection)

    finally:

        connection.close()

    # =====================================
    # STEP 7: DASHBOARD METRICS
    # =====================================

    st.subheader("📊 System Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Registered Users",
        total_users
    )

    col2.metric(
        "Total Saved Errors",
        total_errors
    )

    col3.metric(
        "Error Types Found",
        len(error_types)
    )

    st.divider()

    # =====================================
    # STEP 8: ERROR ANALYTICS
    # =====================================

    st.subheader("📈 Error Type Analytics")

    if not error_types.empty:

        fig = px.bar(
            error_types,
            x="error_type",
            y="total",
            title="Python Error Distribution",
            labels={
                "error_type": "Error Type",
                "total": "Number of Errors"
            },
            text="total"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # =====================================
        # STEP 9: PIE CHART
        # =====================================

        st.subheader("🥧 Error Type Percentage")

        pie_chart = px.pie(
            error_types,
            names="error_type",
            values="total",
            title="Error Type Distribution",
            hole=0.4
        )

        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )

    else:

        st.info(
            "No error history available for analytics yet."
        )

    st.divider()

    # =====================================
    # STEP 10: RECENT ERRORS TABLE
    # =====================================

    st.subheader("📋 Recent Error Records")

    if not recent_errors.empty:

        st.dataframe(
            recent_errors,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No saved error records found.")

    st.divider()

    # =====================================
    # STEP 11: USER INFORMATION
    # =====================================

    st.subheader("👥 Registered Users")

    connection = get_connection()

    try:

        users = pd.read_sql_query("""
            SELECT
                user_id,
                username,
                email,
                created_at
            FROM users
            ORDER BY user_id DESC
        """, connection)

    finally:

        connection.close()

    if not users.empty:

        st.dataframe(
            users,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No registered users found.")

    st.success("Admin Dashboard Loaded Successfully!")


# =====================================
# STEP 12: TEST PROGRAM
# =====================================

if __name__ == "__main__":

    st.set_page_config(
        page_title="BugSense AI Admin",
        page_icon="🛠️",
        layout="wide"
    )

    show_admin_dashboard()

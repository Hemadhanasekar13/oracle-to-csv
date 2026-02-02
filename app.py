import streamlit as st
import oracledb
import pandas as pd

st.set_page_config(page_title="Oracle → CSV Export PoC", layout="centered")

st.title("Oracle to CSV Export (PoC Demo)")

st.info("Tip: If you don't have Oracle access, use Demo Mode below.")

# --- Demo Mode ---
if st.button("Use Demo Data (No Oracle Required)"):
    demo_data = {
        "EMP_ID": [101, 102, 103],
        "NAME": ["Alice", "Bob", "Charlie"],
        "DEPARTMENT": ["IT", "Finance", "HR"],
        "SALARY": [60000, 55000, 58000],
    }
    df_demo = pd.DataFrame(demo_data)

    st.success("Demo data loaded!")
    st.dataframe(df_demo)

    csv = df_demo.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Demo CSV",
        data=csv,
        file_name="demo_employees.csv",
        mime="text/csv"
    )

st.divider()

# --- Real Oracle Form ---
with st.form("db_form"):
    st.subheader("Oracle Connection")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    host = st.text_input("Host (e.g. 10.10.10.1 or db.mycompany.com)")
    port = st.text_input("Port", value="1521")
    service_name = st.text_input("Service Name")

    st.subheader("Table Details")
    schema_name = st.text_input("Schema Name")
    table_name = st.text_input("Table Name")

    submit = st.form_submit_button("Export to CSV")

if submit:
    try:
        dsn = f"{host}:{port}/{service_name}"
        conn = oracledb.connect(user=username, password=password, dsn=dsn)

        query = f"SELECT * FROM {schema_name}.{table_name}"
        df = pd.read_sql(query, conn)

        conn.close()

        st.success(f"Exported {len(df)} rows successfully!")
        st.dataframe(df.head())

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download CSV",
            data=csv,
            file_name=f"{table_name}.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"Error: {e}")

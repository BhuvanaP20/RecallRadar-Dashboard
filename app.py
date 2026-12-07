c4.metric("Average Vehicles / Campaign", f"{average:,.2f}" if pd.notna(average) else "N/A")

st.divider()
left, right = st.columns(2)
annual = (filtered.dropna(subset=["Recall_Year"])
          .groupby("Recall_Year", as_index=False)
          .agg(Recall_Campaigns=("Record_No", "count"),
               Target_Vehicles=("Target_Recall_Vehicles", "sum")))
with left:
    st.subheader("Annual Recall Campaign Trend")
    if not annual.empty:
        fig = px.bar(annual, x="Recall_Year", y="Recall_Campaigns",
                     labels={"Recall_Year":"Recall Year","Recall_Campaigns":"Campaigns"},
                     color_discrete_sequence=[BLUE])
        fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No annual data for the selected filters.")
with right:
    st.subheader("Target Recall Vehicles by Year")
    if not annual.empty:
        fig = px.line(annual, x="Recall_Year", y="Target_Vehicles", markers=True,
                      labels={"Recall_Year":"Recall Year","Target_Vehicles":"Target Vehicles"},
                      color_discrete_sequence=[TEAL])
        fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No annual data for the selected filters.")

st.divider()
left, right = st.columns([1.2, 0.8])
manufacturer = (filtered.groupby("Manufacturer_Name", as_index=False)
                .agg(Recall_Campaigns=("Record_No", "count"),
                     Target_Vehicles=("Target_Recall_Vehicles", "sum"))
                .sort_values("Target_Vehicles", ascending=False))
with left:
    st.subheader("Top 10 Manufacturers by Target Recall Vehicles")
    top10 = manufacturer.head(10).sort_values("Target_Vehicles")
    if not top10.empty:
        fig = px.bar(top10, x="Target_Vehicles", y="Manufacturer_Name",
                     orientation="h",
                     labels={"Target_Vehicles":"Target Recall Vehicles",
                             "Manufacturer_Name":"Manufacturer"},
                     color_discrete_sequence=[BLUE])
        fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Target Vehicle Distribution")
    vals = filtered["Target_Recall_Vehicles"].dropna()
    if not vals.empty:
        fig = px.histogram(vals, nbins=30, labels={"value":"Target Recall Vehicles"},
                           color_discrete_sequence=[TEAL])
        fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("Campaign Data")
st.dataframe(filtered.sort_values("Voluntary_Recall_Date", ascending=False),
             use_container_width=True, hide_index=True)

st.download_button("⬇ Download filtered campaign data",
                   data=filtered.to_csv(index=False).encode("utf-8-sig"),
                   file_name="RecallRadar_Filtered_Data.csv",
                   mime="text/csv")

with st.expander("Data quality & interpretation notes"):
    st.write(f"Rows in source dataset: {len(df):,}")
    st.write(f"Fully duplicated rows: {int(df.duplicated().sum()):,}")
    st.write("Missing values are retained; no imputation is performed.")
    st.write("Target recall vehicles represent campaign coverage, not confirmed failures or exposure-adjusted reliability rates.")
    st.write("The 2026 data is partial through 30 September 2026.")
    st.write("The SIAM CSV does not contain a separate vehicle-class field. Defect-text classification, clustering, predictive modelling and formal outlier detection are not implemented.")

import streamlit as st
import pandas as pd
import os

# --------- Page Config ---------
st.set_page_config(page_title="GreenPulse", page_icon="🌿", layout="wide")
st.title("🌿 GreenPulse – Clean & Green Civic Issue Reporter & Dashboard")

# --------- File & Folder Setup ---------
file_path = "issues.csv"
upload_folder = "uploads"

if not os.path.exists(file_path):
    df = pd.DataFrame(columns=["Issue", "Description", "Location", "Category", "Photo", "Status"])
    df.to_csv(file_path, index=False)

if not os.path.exists(upload_folder):
    os.makedirs(upload_folder)

# --------- Tabs ---------
tab1, tab2 = st.tabs(["📝 Report an Issue", "🏛 Municipal Dashboard"])

# ---------------- TAB 1: Citizen Reporting ----------------
with tab1:
    st.header("📝 Report an Issue")

    issue = st.selectbox(
        "Select Issue Type",
        ["Garbage / Waste", "Road / Pavement", "Water / Sewage", "Streetlight / Lighting",
         "Greenery / Trees", "Pollution / Noise", "Traffic / Safety", "Public Amenities", "Other"]
    )

    description = st.text_area("Description of the Issue")
    location = st.text_input("Location (area / landmark)")

    category = st.selectbox(
        "Category",
        ["Overflowing Bins", "Littering", "Illegal Dumping",
         "Potholes", "Cracks in Road", "Broken Sidewalks",
         "Water Leakage", "Sewage Overflow", "Blocked Drains",
         "Streetlight Not Working", "Broken Poles",
         "Dead Trees", "Untrimmed Branches", "Illegal Cutting",
         "Noise Complaint", "Air Pollution", "Smoke/Chemical Hazards",
         "Traffic Signal Issue", "Illegal Parking", "Road Hazards",
         "Broken Benches", "Damaged Bus Stops", "Broken Public Toilets",
         "Other"]
    )

    photo = st.file_uploader("Upload Photo (optional)", type=["jpg", "jpeg", "png"])
    status = "Pending"

    if st.button("Submit Issue"):
        if issue.strip() == "" or description.strip() == "" or location.strip() == "":
            st.warning("⚠ Please fill all required fields!")
        else:
            # Save uploaded photo
            photo_name = ""
            if photo:
                photo_name = photo.name
                with open(os.path.join(upload_folder, photo_name), "wb") as f:
                    f.write(photo.getbuffer())

            # Save issue to CSV
            new_data = pd.DataFrame([[issue, description, location, category, photo_name, status]],
                                    columns=["Issue", "Description", "Location", "Category", "Photo", "Status"])
            new_data.to_csv(file_path, mode="a", header=False, index=False)
            st.success("✅ Issue submitted successfully!")
            st.balloons()

    st.markdown("---")
    st.subheader("📌 All Reported Issues & Status")
    df = pd.read_csv(file_path)
    if not df.empty:
        for index, row in df.iterrows():
            st.write(f"*Issue:* {row['Issue']}  |  *Location:* {row['Location']}  |  *Status:* {row['Status']}")
            st.write(f"*Description:* {row['Description']}")
            if row['Photo']:
                try:
                    st.image(os.path.join(upload_folder, row['Photo']), width=300)
                except:
                    st.warning("Image not found.")
            st.markdown("---")
    else:
        st.info("No issues reported yet.")

# ---------------- TAB 2: Municipal Dashboard ----------------
with tab2:
    st.header("🏛 Municipal Dashboard")

    df = pd.read_csv(file_path)
    if not df.empty:
        st.subheader("📋 Reported Issues")
        st.dataframe(df)

        st.subheader("🔄 Update Issue Status")
        issue_types = df['Issue'].unique().tolist()
        selected_issue = st.selectbox("Select Issue Type", issue_types)

        locations_for_issue = df[df['Issue'] == selected_issue]['Location'].tolist()
        selected_location = st.selectbox("Select Location", locations_for_issue)

        new_status = st.selectbox("Select New Status", ["Pending", "In Progress", "Resolved"])

        if st.button("Update Status"):
            df.loc[(df['Issue'] == selected_issue) & (df['Location'] == selected_location), "Status"] = new_status
            df.to_csv(file_path, index=False)
            st.success(f"✅ Status updated for '{selected_issue}' at '{selected_location}'!")
    else:
        st.info("No issues reported yet.")
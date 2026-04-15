import streamlit as st
import pandas as pd
from house_backend import predict_house_price
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

# ==========================================
# Load Dataset
# ==========================================

df = pd.read_csv("india_housing_prices.csv")

st.set_page_config(page_title="AI House Price Predictor", layout="wide")
st.title("🏠 AI House Price Predictor with 5-Year Forecast")
st.markdown("---")

# ==========================================
# State & City Selection
# ==========================================

states = sorted(df["State"].dropna().unique())
selected_state = st.selectbox("Select State", states)

cities = sorted(
    df[df["State"] == selected_state]["City"].dropna().unique()
)
selected_city = st.selectbox("Select City", cities)

st.markdown("---")

# ==========================================
# Property Details
# ==========================================

st.subheader("🏡 Property Details")

col1, col2 = st.columns(2)

with col1:
    Property_Type = st.selectbox(
        "Property Type",
        sorted(df["Property_Type"].dropna().unique())
    )

    Furnished_Status = st.selectbox(
        "Furnished Status",
        sorted(df["Furnished_Status"].dropna().unique())
    )

    Facing = st.selectbox(
        "Facing",
        sorted(df["Facing"].dropna().unique())
    )

    Owner_Type = st.selectbox(
        "Owner Type",
        sorted(df["Owner_Type"].dropna().unique())
    )

with col2:
    Public_Transport_Accessibility = st.selectbox(
        "Public Transport",
        sorted(df["Public_Transport_Accessibility"].dropna().unique())
    )

    Parking_Space = st.selectbox(
        "Parking",
        sorted(df["Parking_Space"].dropna().unique())
    )

    Security = st.selectbox(
        "Security",
        sorted(df["Security"].dropna().unique())
    )

    Availability_Status = st.selectbox(
        "Availability",
        sorted(df["Availability_Status"].dropna().unique())
    )

# ==========================================
# Amenities (Single Select Values)
# ==========================================

st.subheader("🏢 Amenities")

amenity_list = ["Playground", "Gym", "Garden", "Pool", "Clubhouse"]

selected_amenities = st.multiselect(
    "Select Amenities",
    amenity_list
)

Amenities = ", ".join(selected_amenities) if selected_amenities else ""

# ==========================================
# Numeric Details
# ==========================================

st.markdown("### 📐 Numeric Details")

col3, col4 = st.columns(2)

with col3:
    BHK = st.number_input("BHK", min_value=1, value=3)
    Size_in_SqFt = st.number_input("Size (SqFt)", min_value=500, value=1500)
    Price_per_SqFt = st.number_input(
        "Price per SqFt",
        min_value=1000,
        value=5000
    )
    Floor_No = st.number_input("Floor Number", min_value=0, value=5)

with col4:
    Total_Floors = st.number_input("Total Floors", min_value=1, value=10)
    Age_of_Property = st.number_input("Age of Property", min_value=0, value=3)
    Nearby_Schools = st.number_input("Nearby Schools", min_value=0, value=2)
    Nearby_Hospitals = st.number_input("Nearby Hospitals", min_value=0, value=2)

st.markdown("---")

# ==========================================
# Prediction
# ==========================================

if st.button("🔍 Predict House Price"):

    features = {
        "State": selected_state,
        "City": selected_city,
        "Property_Type": Property_Type,
        "Furnished_Status": Furnished_Status,
        "Public_Transport_Accessibility": Public_Transport_Accessibility,
        "Parking_Space": Parking_Space,
        "Security": Security,
        "Amenities": Amenities,
        "Facing": Facing,
        "Owner_Type": Owner_Type,
        "Availability_Status": Availability_Status,
        "BHK": BHK,
        "Size_in_SqFt": Size_in_SqFt,
        "Price_per_SqFt": Price_per_SqFt,
        "Floor_No": Floor_No,
        "Total_Floors": Total_Floors,
        "Age_of_Property": Age_of_Property,
        "Nearby_Schools": Nearby_Schools,
        "Nearby_Hospitals": Nearby_Hospitals,
    }

    result = predict_house_price(features)

    st.success("Prediction Generated Successfully!")
    st.subheader("📊 Result")
    st.text(result)

    # ==========================================
    # PDF Generation
    # ==========================================

    pdf_file = "house_price_report.pdf"
    doc = SimpleDocTemplate(pdf_file)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(
        Paragraph("House Price Prediction Report", styles['Heading1'])
    )
    elements.append(Spacer(1, 0.5 * inch))
    elements.append(
        Paragraph(result.replace("\n", "<br/>"), styles['Normal'])
    )

    doc.build(elements)

    with open(pdf_file, "rb") as f:
        st.download_button(
            "📄 Download PDF Report",
            f,
            file_name="house_price_report.pdf"
        )





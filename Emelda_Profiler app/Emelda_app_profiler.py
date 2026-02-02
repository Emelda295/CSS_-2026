import streamlit as st
import pandas as pd


st.title(" Organic Fertilization and Soybean Rhizosphere Analysis")


# RESEARCHER PROFILE

st.header("Researcher Overview")

name = "MSc. Ijeoma Emelda Osuji"
field = "Microbiology"
institution = "North-West University"

st.write(f"**Name:** {name}")
st.write(f"**Field:** {field}")
st.write(f"**Institution:** {institution}")

# Profile Image 
st.image(
    "data:image/jpeg;base64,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", caption="MSC Emelda"
)

st.markdown("""
This application presents an interactive analysis of how **organic fertilization**
(cattle dung and poultry waste) influences the **physicochemical properties of soybean
rhizosphere and bulk soils**, and how these changes relate to **fungal community structure
and ecological function**.
""")


# SUPPLEMENTARY TABLE 1 DATA

soil_data = pd.DataFrame({
    "Treatment": ["Cattle dung", "Poultry waste", "Bulk soil", "Control"],
    "Clay (%)": [18.11, 18.05, 16.17, 18.16],
    "Sand (%)": [77.98, 77.98, 78.06, 77.97],
    "Silt (%)": [4.01, 4.01, 6.00, 3.90],
    "P (mg/kg)": [27.88, 34.17, 10.20, 15.12],
    "Na (mg/kg)": [28.11, 27.98, 25.13, 44.03],
    "K (mg/kg)": [21.00, 13.00, 12.92, 17.98],
    "Ca (mg/kg)": [46.95, 48.01, 32.94, 41.94],
    "Mg (mg/kg)": [23.99, 14.01, 16.64, 22.62],
    "pH": [7.29, 7.25, 7.27, 7.79],
    "EC (mS/m)": [48.41, 48.98, 58.95, 49.01],
    "NH4-N (mg/kg)": [8.98, 6.09, 6.72, 5.18],
    "NO3-N (mg/kg)": [11.08, 13.25, 5.84, 12.09]
})


# DROPDOWN ANALYSIS MENU

st.header("Soil Analysis Viewer")

analysis_option = st.selectbox(
    "Select an analysis to display",
    [
        "View Supplementary Table 1",
        "Macronutrient Distribution",
        "Nitrogen Dynamics",
        "Soil Texture",
        "Soil pH",
        "Scientific Interpretation"
    ]
)


# CONDITIONAL DISPLAY BASED ON DROPDOWN

if analysis_option == "View Supplementary Table 1":
    st.subheader("Supplementary Table 1: Physicochemical Properties")
    st.dataframe(soil_data)
    st.info("Values are means. Different superscript letters in the original table indicate significant differences (p < 0.05).")

elif analysis_option == "Macronutrient Distribution":
    st.subheader("Macronutrient Distribution Across Treatments")
    st.bar_chart(
        soil_data.set_index("Treatment")[["P (mg/kg)", "K (mg/kg)", "Ca (mg/kg)", "Mg (mg/kg)"]]
    )

elif analysis_option == "Nitrogen Dynamics":
    st.subheader("Soil Nitrogen Forms")
    st.bar_chart(
        soil_data.set_index("Treatment")[["NH4-N (mg/kg)", "NO3-N (mg/kg)"]]
    )

elif analysis_option == "Soil Texture":
    st.subheader("Soil Texture Composition")
    st.bar_chart(
        soil_data.set_index("Treatment")[["Clay (%)", "Sand (%)", "Silt (%)"]]
    )

elif analysis_option == "Soil pH":
    st.subheader("Soil pH Across Treatments")
    st.line_chart(
        soil_data.set_index("Treatment")[["pH"]]
    )

elif analysis_option == "Scientific Interpretation":
    st.subheader("Interpretation of Results")
    st.markdown("""
Organic fertilization significantly altered the physicochemical properties of soybean
rhizosphere soils. Poultry waste–amended soils exhibited the highest available phosphorus
and nitrate nitrogen concentrations, indicating rapid nutrient mineralization.
Cattle dung treatments maintained elevated levels of exchangeable potassium, calcium,
magnesium, and ammonium nitrogen, supporting sustained nutrient release and enhanced
microbial activity.

Bulk soil showed comparatively lower nutrient availability and higher electrical
conductivity, emphasizing the importance of rhizosphere-driven processes in nutrient
enrichment. Soil pH remained near neutral across all treatments, providing favorable
conditions for fungal growth and metabolic activity.

Overall, cattle dung favored diverse and functionally rich saprotrophic fungal communities,
whereas poultry waste promoted nutrient-responsive taxa. These findings demonstrate that
organic fertilizer type distinctly shapes rhizosphere microbial ecology and has important
implications for sustainable soybean production.
""")


# CONTACT

st.header("Contact Information")
st.write("**Email:** emeldaij295@gmail.com")

import streamlit as st
import pandas as pd
import numpy as np
import pickle

# Load model
model = pickle.load(open('laptop_price_model.pkl', 'rb'))

st.set_page_config(
    page_title="Laptop Price Predictor",
    page_icon="💻",
    layout="centered"
)

st.title("💻 Laptop Price Predictor")
st.write("Enter laptop specifications to predict the price.")

# Inputs

company = st.selectbox(
    "Company",
    ['Apple','HP','Dell','Lenovo','Asus','Acer','MSI','Toshiba','Huawei','Microsoft','Razer','Samsung','Google','LG','Chuwi','Mediacom','Vero','Xiaomi','Fujitsu']
)

type_name = st.selectbox(
    "Laptop Type",
    ['Notebook','Ultrabook','Gaming','2 in 1 Convertible','Workstation','Netbook']
)

ram = st.selectbox(
    "RAM (GB)",
    [2,4,6,8,12,16,24,32,64]
)

weight = st.number_input(
    "Weight (kg)",
    min_value=0.5,
    max_value=5.0,
    value=1.5
)

touchscreen = st.selectbox(
    "Touchscreen",
    [0,1]
)

ips = st.selectbox(
    "IPS Display",
    [0,1]
)

ppi = st.number_input(
    "PPI",
    min_value=50.0,
    max_value=400.0,
    value=141.0
)

cpu_brand = st.selectbox(
    "CPU Brand",
    [
        'Intel Core i3',
        'Intel Core i5',
        'Intel Core i7',
        'AMD Ryzen 5',
        'AMD Ryzen 7',
        'Other Intel Processor',
        'AMD Processor',
        'Other Processor'
    ]
)

ssd = st.number_input(
    "SSD Storage (GB)",
    min_value=0,
    max_value=2000,
    value=256
)

hdd = st.number_input(
    "HDD Storage (GB)",
    min_value=0,
    max_value=3000,
    value=0
)

flash = st.number_input(
    "Flash Storage (GB)",
    min_value=0,
    max_value=512,
    value=0
)

hybrid = st.number_input(
    "Hybrid Storage (GB)",
    min_value=0,
    max_value=2000,
    value=0
)

gpu_brand = st.selectbox(
    "GPU Brand",
    ['Intel','AMD','Nvidia']
)

os = st.selectbox(
    "Operating System",
    ['Windows','Mac','Linux','Other']
)

if st.button("Predict Price"):

    query = pd.DataFrame({
        'Company':[company],
        'TypeName':[type_name],
        'Ram':[ram],
        'Weight':[weight],
        'Touchscreen':[touchscreen],
        'IPS':[ips],
        'PPI':[ppi],
        'Cpu Brand':[cpu_brand],
        'SSD':[ssd],
        'HDD':[hdd],
        'Flash':[flash],
        'Hybrid':[hybrid],
        'Gpu Brand':[gpu_brand],
        'OS':[os]
    })

    prediction = model.predict(query)[0]

    actual_price = np.exp(prediction)

    st.success(
        f"Estimated Laptop Price: ₹{actual_price:,.0f}"
    )
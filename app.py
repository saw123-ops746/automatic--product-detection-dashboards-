import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Smart Factory Dashboard")

# Example Data
data = {"Bottle": 22, "Defective": 3}
df = pd.DataFrame(list(data.items()), columns=["Category", "Count"])

st.write("### Production Data")
st.dataframe(df)

# Bar Chart
fig, ax = plt.subplots()
ax.bar(df["Category"], df["Count"])
st.pyplot(fig)

# Pie Chart
fig2, ax2 = plt.subplots()
ax2.pie(df["Count"], labels=df["Category"], autopct="%1.1f%%")
st.pyplot(fig2)
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/data")
def get_data():
    return jsonify({"bottle": 22, "defective": 3})

if __name__ == "__main__":
    app.run(debug=True) 
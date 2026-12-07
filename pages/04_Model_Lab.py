import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import precision_score, recall_score, f1_score, balanced_accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split

from visualization.theme import apply_theme

st.set_page_config(page_title="Model Lab", layout="wide")
apply_theme()
st.title("Model Lab")
if "processed_df" not in st.session_state:
    st.info("Load a dataset first.")
    st.stop()
df = st.session_state["processed_df"].copy()
features = [c for c in ["Tmax","Tmin","Tavg","Rain","Temp_Range","Month","Tmax_7day_avg","Temperature_Deviation"] if c in df]
if "Heatwave_Rebuilt" not in df:
    st.warning("No reconstructed target is available.")
    st.stop()
model_name = st.selectbox("Classification model", ["Random Forest", "Gradient Boosting"])
if st.button("Train on chronological data"):
    data = df.dropna(subset=features+["Heatwave_Rebuilt"]).sort_values("Date")
    X = data[features]
    y = data["Heatwave_Rebuilt"]
    split = int(len(data)*0.8)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]
    model = RandomForestClassifier(n_estimators=120, random_state=42, class_weight="balanced", n_jobs=-1) if model_name=="Random Forest" else GradientBoostingClassifier(random_state=42)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    metrics = pd.DataFrame([{
        "Precision": precision_score(y_test,pred,zero_division=0),
        "Recall": recall_score(y_test,pred,zero_division=0),
        "F1": f1_score(y_test,pred,zero_division=0),
        "Balanced accuracy": balanced_accuracy_score(y_test,pred),
    }])
    st.subheader("Validation metrics")
    st.dataframe(metrics, use_container_width=True)
    st.subheader("Confusion matrix")
    st.dataframe(pd.DataFrame(confusion_matrix(y_test,pred), index=["Actual 0","Actual 1"], columns=["Predicted 0","Predicted 1"]), use_container_width=True)
    if hasattr(model, "feature_importances_"):
        importance = pd.DataFrame({"Feature": features, "Importance": model.feature_importances_}).sort_values("Importance", ascending=False)
        st.subheader("Feature importance")
        st.dataframe(importance, use_container_width=True)

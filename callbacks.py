import joblib
import pandas as pd
from dash import Input, Output, State

from graphs import create_visual_figures

clf_model = joblib.load("random_forest_classifier.joblib")
reg_model = joblib.load("random_forest_regressor.joblib")
label_encoder = joblib.load("label_encoder_obesity.joblib")
scaler_classifier = joblib.load("scaler_classifier.joblib")

columns_classifier = joblib.load("columns_classifier.joblib")
columns_regressor = joblib.load("columns_regressor.joblib")


def build_input(columns, gender, age, height, weight, family, favc, fcvc, ncp,
                caec, smoke, ch2o, scc, faf, tue, calc, mtrans):
    data = {col: 0 for col in columns}

    values = {
        "Gender": gender,
        "Age": age,
        "Height": height,
        "Weight": weight,
        "BMI": weight / (height ** 2) if height and weight else 0,
        "family_history_with_overweight": family,
        "FAVC": favc,
        "FCVC": fcvc,
        "NCP": ncp,
        "CAEC": caec,
        "SMOKE": smoke,
        "CH2O": ch2o,
        "SCC": scc,
        "FAF": faf,
        "TUE": tue,
        "CALC": calc,
    }

    for col, value in values.items():
        if col in data:
            data[col] = value

    mtrans_col = f"MTRANS_{mtrans}"
    if mtrans_col in data:
        data[mtrans_col] = 1

    return pd.DataFrame([data], columns=columns)


def register_callbacks(app):
    @app.callback(
        Output("graph-obesity", "figure"),
        Output("graph-gender", "figure"),
        Output("graph-activity", "figure"),
        Output("graph-water", "figure"),
        Output("graph-age", "figure"),
        Output("graph-correlation", "figure"),
        Input("gender-filter", "value"),
        Input("obesity-filter", "value"),
    )
    def update_graphs(selected_gender, selected_obesity):
        return create_visual_figures(selected_gender, selected_obesity)

    @app.callback(
        Output("classifier-output", "children"),
        Input("btn-classifier", "n_clicks"),
        State("clf-gender", "value"),
        State("clf-age", "value"),
        State("clf-height", "value"),
        State("clf-weight", "value"),
        State("clf-family", "value"),
        State("clf-favc", "value"),
        State("clf-fcvc", "value"),
        State("clf-ncp", "value"),
        State("clf-caec", "value"),
        State("clf-smoke", "value"),
        State("clf-ch2o", "value"),
        State("clf-scc", "value"),
        State("clf-faf", "value"),
        State("clf-tue", "value"),
        State("clf-calc", "value"),
        State("clf-mtrans", "value"),
    )
    def predict_classifier(n_clicks, gender, age, height, weight, family, favc, fcvc,
                           ncp, caec, smoke, ch2o, scc, faf, tue, calc, mtrans):
        if n_clicks == 0:
            return ""

        X_clf = build_input(
            columns_classifier, gender, age, height, weight, family, favc,
            fcvc, ncp, caec, smoke, ch2o, scc, faf, tue, calc, mtrans
        )

        X_clf_scaled = scaler_classifier.transform(X_clf)
        obesity_code = clf_model.predict(X_clf_scaled)[0]
        obesity_level = label_encoder.inverse_transform([obesity_code])[0]

        return f"Nivel de obesidad predicho: {obesity_level}"

    @app.callback(
        Output("regressor-output", "children"),
        Input("btn-regressor", "n_clicks"),
        State("reg-gender", "value"),
        State("reg-age", "value"),
        State("reg-height", "value"),
        State("reg-family", "value"),
        State("reg-favc", "value"),
        State("reg-fcvc", "value"),
        State("reg-ncp", "value"),
        State("reg-caec", "value"),
        State("reg-smoke", "value"),
        State("reg-ch2o", "value"),
        State("reg-scc", "value"),
        State("reg-faf", "value"),
        State("reg-tue", "value"),
        State("reg-calc", "value"),
        State("reg-mtrans", "value"),
    )
    def predict_regressor(n_clicks, gender, age, height, family, favc, fcvc,
                          ncp, caec, smoke, ch2o, scc, faf, tue, calc, mtrans):
        if n_clicks == 0:
            return ""

        X_reg = build_input(
            columns_regressor, gender, age, height, None, family, favc,
            fcvc, ncp, caec, smoke, ch2o, scc, faf, tue, calc, mtrans
        )

        predicted_weight = reg_model.predict(X_reg)[0]
        return f"Peso corporal estimado: {predicted_weight:.2f} kg"

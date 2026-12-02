import re

import pandas as pd
from streamlit.testing.v1 import AppTest

from train import build_and_train_pipeline


def predict_with_defaults():
    build_and_train_pipeline()
    at = AppTest.from_file("../app.py").run()
    at.button[0].click().run()
    text = at.markdown[0].value
    return float(re.search(r"\$(-?[\d,]+\.\d+)", text).group(1).replace(",", "")), text


def test_default_inputs_give_plausible_price():
    price, text = predict_with_defaults()
    # Ames sale prices range from about $13k to $755k.
    assert 50_000 < price < 500_000, text


def test_default_inputs_match_similar_houses():
    # The app's defaults: Overall Qual 5, Gr Liv Area 1500.
    data = pd.read_csv("AmesHousing.csv")
    similar = data[(data["Overall Qual"] == 5) & data["Gr Liv Area"].between(1300, 1700)]
    low, high = similar["SalePrice"].quantile([0.1, 0.9])

    price, text = predict_with_defaults()
    assert low < price < high, f"{text} not in ${low:,.0f}-${high:,.0f}"

import re

from streamlit.testing.v1 import AppTest

from train import build_and_train_pipeline


def test_default_inputs_give_plausible_price():
    build_and_train_pipeline()

    at = AppTest.from_file("../app.py").run()
    at.button[0].click().run()

    text = at.markdown[0].value
    price = float(re.search(r"\$(-?[\d,]+\.\d+)", text).group(1).replace(",", ""))
    # Ames sale prices range from about $13k to $755k.
    assert 50_000 < price < 500_000, text

import pandas as pd
import os

def save_report(results):

    os.makedirs("reports", exist_ok=True)

    df = pd.DataFrame(results)

    df.to_csv(
        "reports/seo_report.csv",
        index=False
    )

    print("SEO report saved.")
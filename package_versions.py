# enter in a cell to list all packages available in Excel

import importlib.metadata
import pandas as pd

df = pd.DataFrame(
    sorted(
        [(dist.metadata["Name"], dist.version)
         for dist in importlib.metadata.distributions()],
        key=lambda x: x[0].lower()
    ),
    columns=["Package", "Version"]
)

df

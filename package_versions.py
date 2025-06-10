# enter in a cell to list all packages available in Excel

import sys
import pkg_resources
import pandas as pd

df = pd.DataFrame(
        sorted([(p.project_name, p.version) for p in pkg_resources.working_set]), 
        columns=['Package', 'Version']
)

df

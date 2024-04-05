import pandas as pd
from CFG_Builder import CFG
from ImportedModules import ImportedModules

libFile = "/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_affinity_propagation.py"

cfg_builder = CFG(FilePath = libFile)
cfg_builder.svg_build()
cfg_builder.parse_svg()
cfg_builder.get_calls()


im = ImportedModules(FilePath=libFile)
imported_modules = im.getImportedMethods()
imported_modules = pd.DataFrame(imported_modules)
imported_modules_path = list(set(imported_modules["Path"].to_numpy()))
imported_modules_path.remove("")

# print(imported_modules_path)

# from sklearn.cluster import AffinityPropagation
# import inspect
# source_code = inspect.getsource(AffinityPropagation.fit)
# print(source_code)

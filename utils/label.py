import os
import json
from utils.constants import *

CONST_EXT_JSON = ".json"

class Label():
    def __init__(self, path, label_format="custom"):
        path = os.path.abspath(path)
        assert os.path.isfile(path) and os.path.exists(path)
        assert label_format in CONST_LIST_LABEL_FORMAT

        self.path = path
        self.basename = os.path.basename(self.path)
        self.ext = os.path.splitext(self.basename)[-1].lower()
        self._load_file()
        

    def _load_file(self):
        match self.ext:
            case ".json":
                self._load_json_file()
                return

            case _:
                raise ValueError(f"Can't read label file: {self.basename}")

    def _load_json_file(self):
        with open(self.path, 'r') as json_file:
            self.label_dict = json.load(json_file)
    
    def _set_target(self, target="class"):
        assert target in CONST_LIST_TARGET
        self.target = target
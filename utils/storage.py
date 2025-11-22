import os

class Storage():
    def __init__(self, path:str=None):
        self.path = os.path.abspath(path) if path != None else os.path.abspath(__file__)
        self.file_list = []
    
    def load_file_list(self, ext_list=[], subdir:bool=False):
        assert type(ext_list) == list

        if subdir:      # Search sub-directories
            for r, d, f in os.walk(self.path):
                relative_path = r.split(os.path.join(self.path, ""))[-1]
                self.file_list += [{"dir": relative_path, "file": file} for file in f if os.path.splitext(file)[-1] in ext_list]
        else:
            self.file_list += [os.listdir()]

    def get_file_list(self, include_root:bool=False):
        return sorted([os.path.join(self.path, file["dir"], file["file"]) for file in self.file_list]) if include_root else sorted([os.path.join(file["dir"], file["file"]) for file in self.file_list])

if __name__ == "__main__":
    print(f"test: {__file__}")
    a = Storage("./test")
    print(f"Storage Path: {a.path}")
    extension = ".json"
    subdir = True
    print(f"Start load files: {extension} / subdir: {subdir}")
    a.load_file_list(extension, subdir)
    print(f"Success to load files: {len(a.file_list)}")
    print(f"Sample file: {a.file_list[0]}")
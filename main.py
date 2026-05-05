class FileSystem:
    def __init__(self):
        self.files = {}
        self.directories = {}

    def mkdir(self, name):
        self.directories[name] = {}

    def touch(self, name):
        self.files[name] = ""

    def ls(self):
        return list(self.files.keys()) + list(self.directories.keys())

    def cd(self, name):
        if name in self.directories:
            return self.directories[name]
        else:
            return None

    def rm(self, name):
        if name in self.files:
            del self.files[name]
        elif name in self.directories:
            del self.directories[name]

    def tree(self):
        print("Files:")
        for file in self.files:
            print(file)
        print("Directories:")
        for directory in self.directories:
            print(directory)

class File:
    def __init__(self, name, content):
        self.name = name
        self.content = content

    def read(self):
        return self.content

    def write(self, content):
        self.content = content

class Directory:
    def __init__(self, name):
        self.name = name
        self.files = {}
        self.directories = {}

    def add_file(self, file):
        self.files[file.name] = file

    def add_directory(self, directory):
        self.directories[directory.name] = directory

    def ls(self):
        return list(self.files.keys()) + list(self.directories.keys())

fs = FileSystem()
fs.mkdir("docs")
fs.mkdir("pics")
fs.touch("file1.txt")
fs.touch("file2.txt")
fs.touch("file3.txt")
print(fs.ls())
fs.cd("docs")
fs.touch("doc1.txt")
fs.touch("doc2.txt")
print(fs.ls())
fs.rm("file1.txt")
fs.tree()
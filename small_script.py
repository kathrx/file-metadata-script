import os
import subprocess

headers = {}

def sort_headers(column_file: str):
    try:
        with open(column_file, 'r') as f:
            for line in f:
                metadata = line.split()
                # print(metadata)
                if metadata[0] not in headers:
                    headers[metadata[0]] = []
                headers[metadata[0]].append(metadata[1])
            for header in headers:
                print(header + ': ' + create_header_string(header))
    except FileNotFoundError:
        print(f'Error: File {column_file} not found')
    except Exception as e:
        print(f'An error occured while reading the file headers')

def create_header_string(file_name: str) -> str:
    delimiter = "\t"  # tab delimiter
    return delimiter.join(headers[file_name])

def clean_file_name(file_name: str) -> str:
    delimiter = '_'
    name_comps = file_name.split(delimiter)

    res = name_comps[0]
    for i in range(1, len(name_comps)-1):
        res += "_" + name_comps[i]

    return res

def convert(directory: str,):
    dir = "C:\\Test\\MyConvertedData"
   
    files = os.listdir(directory)
    count = 0

    for file in files:
        alias = clean_file_name(file)
        new_file = dir + "\\" + alias + "_reduced.txt"
        header = create_header_string(alias)

        with open(new_file, "w") as f:
            f.write(header + "\n")
            with open(directory + "\\" + file, "r") as of:
                for i in range(50):
                    line = of.readline()
                    if not line:
                        break
                    f.write(line)
        count += 1
        if (count % 5) == 0:
            print(str((count * 100) / len(files)) + " files parsed")


sort_headers("C:\\Test\\TESTDATA\\col_headings.txt")
convert("C:\\Test\\TESTDATA")
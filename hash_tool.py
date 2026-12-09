# File Hashing Tool

import argparse
import hashlib
import os
import sys


def ComputeHash(FilePath, Algorithm):
    Hasher = hashlib.new(Algorithm)
    File = open(FilePath, "rb")
    while True:
        Chunk = File.read(65536)
        if not Chunk:
            break
        Hasher.update(Chunk)
    File.close()
    return Hasher.hexdigest()


def SaveHash(FilePath, Algorithm, HashValue, HashesFile):
    File = open(HashesFile, "a")
    File.write(Algorithm + "  " + HashValue + "  " + FilePath + "\n")
    File.close()


def GetSavedHash(FilePath, Algorithm, HashesFile):
    File = open(HashesFile, "r")
    for Line in File:
        Parts = Line.strip().split()
        if len(Parts) >= 3:
            SavedAlgorithm = Parts[0]
            SavedHash = Parts[1]
            SavedPath = Parts[2]
            if SavedPath == FilePath and SavedAlgorithm == Algorithm:
                File.close()
                return SavedHash
    File.close()
    return None


def ListAlgorithms():
    print("Supported hashing algorithms:")
    for Algorithm in sorted(hashlib.algorithms_available):
        print(Algorithm)


def main():
    Parser = argparse.ArgumentParser(description="Create and compare file hash values.")
    Parser.add_argument("-file", help="Path to the file to hash", required=True, type=str)
    Parser.add_argument("-algorithm", help="Hashing algorithm to use", default="sha256", type=str)
    Parser.add_argument("-save", help="Save the hash to the hashes file", action="store_true")
    Parser.add_argument("-print", help="Print the hash to the screen", action="store_true")
    Parser.add_argument("-compare", help="Compare the file to its saved hash", action="store_true")
    Parser.add_argument("-listalgs", help="List the supported hashing algorithms", action="store_true")

    MyArgs = Parser.parse_args()

    if MyArgs.listalgs:
        ListAlgorithms()
        return

    if os.path.isfile(MyArgs.file) == False:
        print("Error: " + MyArgs.file + " is not a valid file.")
        sys.exit(1)

    if MyArgs.algorithm.lower() not in hashlib.algorithms_available:
        print("Error: " + MyArgs.algorithm + " is not a supported algorithm.")
        print("Use -listalgs to see the supported algorithms.")
        sys.exit(1)

    try:
        HashValue = ComputeHash(MyArgs.file, MyArgs.algorithm.lower())
    except FileNotFoundError:
        print("Error: " + MyArgs.file + " was not found.")
        sys.exit(1)
    except OSError:
        print("Error: could not read " + MyArgs.file + ".")
        sys.exit(1)

    if MyArgs.compare:
        if os.path.isfile("hashes.txt") == False:
            print("Error: hashes.txt does not exist.")
            print("Generate a hash first before you compare it.")
            sys.exit(1)

        SavedHash = GetSavedHash(MyArgs.file, MyArgs.algorithm.lower(), "hashes.txt")
        print("Current: " + MyArgs.algorithm + ": " + HashValue)

        if SavedHash == None:
            print("No saved " + MyArgs.algorithm + " hash was found for " + MyArgs.file + ".")
            sys.exit(1)

        print("Saved: " + MyArgs.algorithm + ": " + SavedHash)

        if HashValue == SavedHash:
            print("Result: MATCH - the file has not changed.")
        else:
            print("Result: MISMATCH - the file has changed.")
        return

    if MyArgs.save == False and MyArgs.print == False:
        MyArgs.save = True
        MyArgs.print = True

    if MyArgs.print:
        print(MyArgs.algorithm + ": " + HashValue)

    if MyArgs.save:
        try:
            SaveHash(MyArgs.file, MyArgs.algorithm.lower(), HashValue, "hashes.txt")
        except OSError:
            print("Error: could not write to hashes.txt.")
            sys.exit(1)
        print("Saved to hashes.txt")

main()

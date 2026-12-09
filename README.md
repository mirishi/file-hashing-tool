Name: Ndagnu j Mirishi
Student ID: 000880712
Class: Python for Networking
Project: File Hashing


What is this project?
I have picked File Hashing for the GitHub script project
The tool makes a hash value for a file. You can print the hash, save it to
a hashes file, or do both. You can also make the hash again later and
compare it to the saved hash to see if the file has changed.
What do I need?
I installed Python 3. I did nothing else
Modules used
- argparse for the command line arguments
- hashlib for making the hash values
- os for checking if the file exists
- sys for sys.exit() when there is an error
All of these are part of Python
Files in this project
- hash_tool.py - the main script
- README.md - this file
- example.txt - a sample file to try the tool with
- hashes.txt - the first hash I saved
How to use it
First run the script from the folder it is in
Make a hash and save it and print it:
python hash_tool.py -file example.txt
sha256: cb4a8dd7976689a92f1ac488c58f53db53eb62569ce8c00f5f690aad9d39af93
Saved to hashes.txt
Make a hash and only print it:
python hash_tool.py -file example.txt -print
Make a hash and only save it:
python hash_tool.py -file example.txt -save
Use a different algorithm:
python hash_tool.py -file example.txt -algorithm md5 -print
See the algorithms you can use:
python hash_tool.py -file example.txt -listalgs
Compare a file to its saved hash:
python hash_tool.py -file example.txt -compare
Current: sha256: cb4a8dd7976689a92f1ac488c58f53db53eb62569ce8c00f5f690aad9d39af93
Saved: sha256: cb4a8dd7976689a92f1ac488c58f53db53eb62569ce8c00f5f690aad9d39af93
Result: MATCH - the file has not changed.
Errors
- If the file does not exist it says the file is not valid.
- If the algorithm is not supported it says so.
- If you try to compare and there is no hashes file, it tells you to
generate a hash first.
- If there is no saved hash for that file, it tells you that too.
Reflection
The hardest part for me was the command line arguments. I had to work out
how to save, print and compare work together, and what happens if you do
not pick any of them. I also had to be careful with hashes.txt so I did not
lose the old hashes when I saved a new one. Testing it was the best part.
I ran it on example.txt and it printed the sha256 hash and saved it, then I
ran it to compare and got MATCH, so the file did not change. It helped me put
file I/O, functions, error checking and argparse together in one project,
and it showed me why hashing is used in IT, to check if a file has been
changed.

This project implements Huffman Coding, a lossless data compression technique using Python.

It reduces the size of text files by assigning shorter binary codes to frequently occurring characters and longer codes to less frequent characters.
- Counts the frequency of characters.
- Creates a Huffman Tree.
- Generates binary codes for characters.
- Compresses text files into .bin files.
- Decompresses files back into their original text.
- huffman.py – Contains the Huffman Coding implementation.
- useHuffman.py – Runs the compression and decompression.
- example.txt – Sample input file.
Run the following command in the terminal:
```
python3 useHuffman.py
```
After running the program:
- example.bin – Compressed file.
- example_decompressed.txt – Decompressed text file.
- Python 3
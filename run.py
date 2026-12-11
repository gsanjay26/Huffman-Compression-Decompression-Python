
from huffman import HuffmanCoding

path = "example.txt"

huffman = HuffmanCoding(path)

compressed_file = huffman.compress()

decompressed_file = huffman.decompress(compressed_file)

print("Compressed file:", compressed_file)
print("Decompressed file:", decompressed_file)

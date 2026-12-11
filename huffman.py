
import heapq
import os


class HuffmanCoding:

    def __init__(self, path):
        self.path = path
        self.heap = []
        self.codes = {}
        self.reverse_codes = {}

    class HeapNode:
        def __init__(self, char, freq):
            self.char = char
            self.freq = freq
            self.left = None
            self.right = None

        def __lt__(self, other):
            return self.freq < other.freq

    def make_frequency_dict(self, text):
        freq = {}

        for char in text:
            if char not in freq:
                freq[char] = 0
            freq[char] += 1

        return freq

    def make_heap(self, freq):
        for char in freq:
            node = self.HeapNode(char, freq[char])
            heapq.heappush(self.heap, node)

    def merge_nodes(self):
        while len(self.heap) > 1:
            node1 = heapq.heappop(self.heap)
            node2 = heapq.heappop(self.heap)

            merged = self.HeapNode(None, node1.freq + node2.freq)
            merged.left = node1
            merged.right = node2

            heapq.heappush(self.heap, merged)

    def make_codes_helper(self, root, code):
        if root is None:
            return

        if root.char is not None:
            if code == "":
                code = "0"

            self.codes[root.char] = code
            self.reverse_codes[code] = root.char
            return

        self.make_codes_helper(root.left, code + "0")
        self.make_codes_helper(root.right, code + "1")

    def make_codes(self):
        if not self.heap:
            return

        root = heapq.heappop(self.heap)
        self.make_codes_helper(root, "")

    def get_encoded_text(self, text):
        encoded = ""

        for char in text:
            encoded += self.codes[char]

        return encoded

    def pad_encoded_text(self, encoded):
        padding = 8 - len(encoded) % 8
        encoded += "0" * padding

        padding_info = format(padding, "08b")
        return padding_info + encoded

    def get_byte_array(self, padded_text):
        byte_array = bytearray()

        for i in range(0, len(padded_text), 8):
            byte = padded_text[i:i + 8]
            byte_array.append(int(byte, 2))

        return byte_array

    def compress(self):
        name, extension = os.path.splitext(self.path)
        output_path = name + ".bin"

        with open(self.path, "r") as file:
            text = file.read()

        if not text:
            with open(output_path, "wb") as output:
                output.write(b"")

            return output_path

        freq = self.make_frequency_dict(text)
        self.make_heap(freq)
        self.merge_nodes()
        self.make_codes()

        encoded = self.get_encoded_text(text)
        padded = self.pad_encoded_text(encoded)
        byte_array = self.get_byte_array(padded)

        with open(output_path, "wb") as output:
            output.write(bytes(byte_array))

        print("Compressed successfully")
        return output_path

    def remove_padding(self, padded_text):
        padding = int(padded_text[:8], 2)

        encoded = padded_text[8:]
        encoded = encoded[:-padding]

        return encoded

    def decode_text(self, encoded):
        code = ""
        decoded = ""

        for bit in encoded:
            code += bit

            if code in self.reverse_codes:
                decoded += self.reverse_codes[code]
                code = ""

        return decoded

    def decompress(self, input_path):
        name, extension = os.path.splitext(self.path)
        output_path = name + "_decompressed.txt"

        with open(input_path, "rb") as file:
            data = file.read()

        if not data:
            decoded = ""
        else:
            bit_string = ""

            for byte in data:
                bits = bin(byte)[2:].rjust(8, "0")
                bit_string += bits

            encoded = self.remove_padding(bit_string)
            decoded = self.decode_text(encoded)

        with open(output_path, "w") as output:
            output.write(decoded)

        print("Decompressed successfully")
        return output_path

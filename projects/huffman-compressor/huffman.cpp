// Build a Huffman code table from source text. generateHuffmanCodes counts
// letters and whitespace within each line after uppercasing, builds a tree
// from their frequencies, and returns the path to each leaf as a bit string.
// The Python tools need a table made from at least two distinct counted
// symbols.
// The CLI in main prompts for the source and table paths, then writes the
// table to the chosen file and prints it.
// compressor.py uses the table to encode text as a line of bits.
// decompressor.py uses the same table to recover the symbols the compressor
// kept, with letters uppercased.

#include <iostream>
#include <fstream>
#include <unordered_map>
#include <string>
#include <queue>
using namespace std;

struct Node {
    char symbol;
    unsigned freq;
    Node *left;
    Node *right;

    Node(char symbol, unsigned freq) : symbol(symbol), freq(freq), left(nullptr), right(nullptr) {}
};

struct comp {
    bool operator()(Node *left, Node *right) {
        return left->freq > right->freq;
    }
};

// Fill huffmanCodes with leaf codes by extending prefix along each branch.
// The CLI and generateHuffmanCodes leave this recursive helper unused.
void printCodes(Node *root, string prefix, unordered_map<char, string> &huffmanCodes) {
    if (!root) {
        return;
    }
    printCodes(root->left, prefix + "0", huffmanCodes);
    printCodes(root->right, prefix + "1", huffmanCodes);
    if (!root->left && !root->right) {
        huffmanCodes[root->symbol] = prefix;
    }
}

// Supply a readable ASCII stream. The generator reads to EOF, counting
// letters and whitespace after uppercasing. getline consumes LF delimiters.
// For Python compatibility, follow the LF line-ending guidance at main.
// With no counted symbols, the generator reads the empty queue without
// checking. One counted symbol gets an empty code.
unordered_map<char, string> generateHuffmanCodes(istream &input) {
    unordered_map<char, unsigned> symbolCounts;
    string line;
    while (getline(input, line)) {
        for (char symbol : line) {
            if (isalpha(symbol) || isspace(symbol)) {
                symbolCounts[toupper(symbol)]++;
            }
        }
    }

    priority_queue<Node *, vector<Node *>, comp> nodesByFrequency;
    for (const auto &entry : symbolCounts) {
        nodesByFrequency.push(new Node(entry.first, entry.second));
    }
    while (nodesByFrequency.size() > 1) {
        Node *left = nodesByFrequency.top();
        nodesByFrequency.pop();
        Node *right = nodesByFrequency.top();
        nodesByFrequency.pop();

        Node *mergedNode = new Node('$', left->freq + right->freq);
        mergedNode->left = left;
        mergedNode->right = right;

        nodesByFrequency.push(mergedNode);
    }
    Node *root = nodesByFrequency.top();
    unordered_map<char, string> huffmanCodes;
    queue<pair<Node *, string>> pendingCodes;
    pendingCodes.push({root, ""});
    while (!pendingCodes.empty()) {
        Node *current = pendingCodes.front().first;
        string currentCode = pendingCodes.front().second;
        pendingCodes.pop();
        if (current->left) {
            pendingCodes.push({current->left, currentCode + "0"});
        }
        if (current->right) {
            pendingCodes.push({current->right, currentCode + "1"});
        }
        if (!current->left && !current->right) {
            huffmanCodes[current->symbol] = currentCode;
        }
    }
    delete root;
    return huffmanCodes;
}

// Choose a readable source and a separate writable table file. Opening the
// table file truncates it before the source is read. The CLI assumes the
// source opens and leaves table write failures unchecked.
//
// Use ASCII source text with LF line endings for the Python tools. A carriage
// return preserved in the C++ input stream can become a table symbol that
// Python treats as a row break.
//
// Each table row contains a symbol, one literal space, and its code. "A 0"
// maps A to 0, and "  10" maps a space to 10.
int main() {
    string sourcePath;
    cout << "Enter file name: ";
    getline(cin, sourcePath);
    ifstream input(sourcePath);
    string tablePath;
    cout << "Enter your output file name, where your codes will be saved: ";
    getline(cin, tablePath);
    ofstream outputFile(tablePath);
    unordered_map<char, string> huffmanCodes = generateHuffmanCodes(input);

    for (const auto &entry : huffmanCodes) {
        cout << entry.first << " " << entry.second << "\n";
        outputFile << entry.first << " " << entry.second << "\n";
    }
    return 0;
}

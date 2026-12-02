// Build the symbol-to-bit-string table used by compressor.py and decompressor.py.
// generateHuffmanCodes counts symbols from a source stream, builds a Huffman
// tree from their frequencies, and uses the paths to leaves as codes. The CLI
// entry point, main, opens the source and prints the resulting table to both
// standard output and the requested destination. Both Python programs use it.
// Give the table a separate path because main truncates the destination
// before it reads the source.
//
// Each row contains a symbol, one literal space, and its code. Quotes mark
// the boundaries of these sample rows.
//
//     "A 0"
//     "  1"
//
// The Python readers split at the last literal space, preserving the space
// symbol in the second row. Use LF line endings if the source stream preserves
// carriage returns. A literal carriage return in a symbol row becomes a line
// break when Python reads the table.
//
// Use a source with at least two distinct eligible symbols after uppercasing
// when encoding and decoding. A single symbol gets an empty code and produces
// no bits. If reading yields no eligible symbols, including when the source
// cannot be opened, the generator calls top() on an empty priority queue,
// which has undefined behavior.
// Use ASCII source text for predictable handling. The generator classifies
// and uppercases bytes using the C character functions. compressor.py uses
// Unicode character rules, and getline keeps line feeds out of the table.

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

// Add each leaf's code to huffmanCodes, starting with str as the prefix.
// generateHuffmanCodes builds its table with a separate breadth-first walk.
void printCodes(Node *root, string str, unordered_map<char, string> &huffmanCodes) {
    if (!root) {
        return;
    }
    printCodes(root->left, str + "0", huffmanCodes);
    printCodes(root->right, str + "1", huffmanCodes);
    if (!root->left && !root->right) {
        huffmanCodes[root->symbol] = str;
    }
}

// Count letters and whitespace after uppercasing each eligible character.
// getline removes line feeds before counting. Supply at least one eligible
// symbol. Repeatedly merge the two least frequent nodes, then add 0 for each
// left edge and 1 for each right edge on the path to a leaf.
// Child nodes remain allocated after return, so repeated calls retain memory.
unordered_map<char, string> generateHuffmanCodes(istream &input) {
    unordered_map<char, unsigned> frequencies;
    string line;
    while (getline(input, line)) {
        for (char c : line) {
            if (isalpha(c) || isspace(c)) {
                frequencies[toupper(c)]++;
            }
        }
    }

    priority_queue<Node *, vector<Node *>, comp> candidates;
    for (const auto &entry : frequencies) {
        candidates.push(new Node(entry.first, entry.second));
    }
    while (candidates.size() > 1) {
        Node *left = candidates.top();
        candidates.pop();
        Node *right = candidates.top();
        candidates.pop();

        Node *mergedNode = new Node('$', left->freq + right->freq);
        mergedNode->left = left;
        mergedNode->right = right;

        candidates.push(mergedNode);
    }
    Node *root = candidates.top();
    unordered_map<char, string> huffmanCodes;
    queue<pair<Node *, string>> pendingNodes;
    pendingNodes.push({root, ""});
    while (!pendingNodes.empty()) {
        Node *current = pendingNodes.front().first;
        string currentCode = pendingNodes.front().second;
        pendingNodes.pop();
        if (current->left) {
            pendingNodes.push({current->left, currentCode + "0"});
        }
        if (current->right) {
            pendingNodes.push({current->right, currentCode + "1"});
        }
        if (!current->left && !current->right) {
            huffmanCodes[current->symbol] = currentCode;
        }
    }
    delete root;
    return huffmanCodes;
}

int main() {
    string sourcePath;
    cout << "Enter file name: ";
    getline(cin, sourcePath);
    ifstream input(sourcePath);
    string tablePath;
    cout << "Enter your output file name, where your codes will be saved: ";
    getline(cin, tablePath);
    // A failed destination write can still leave rows on stdout and return 0.
    ofstream outputFile(tablePath);
    unordered_map<char, string> huffmanCodes = generateHuffmanCodes(input);
    for (const auto &pair : huffmanCodes) {
        cout << pair.first << " " << pair.second << "\n";
        outputFile << pair.first << " " << pair.second << "\n";
    }
    return 0;
}

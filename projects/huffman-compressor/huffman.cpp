/* Build a Huffman codebook from the character frequencies in training text.

   training text -> huffman.cpp -> codebook file
   source text + codebook file -> compressor.py -> text bits
   text bits + the same codebook file -> decompressor.py -> decoded text

   For example, training on "AAAAABB " yields the rows below in any order.
   Quotes show row boundaries and \n denotes a newline. The space symbol's
   row starts with two spaces because each row has a literal space separator.

       "A 1\n"
       "B 01\n"
       "  00\n"

   With that codebook, compressor.py encodes "a b!" as "10001" and
   decompressor.py writes "A B". Keep the codebook with the bits for decoding.

   main prompts for two paths and passes the training stream to
   generateHuffmanCodes. That function builds the tree, assigns codes in
   its own traversal, and returns the character-to-code map to main, which
   writes it as rows to the codebook stream and standard output. Supply
   separate files.

   For a round trip, use ASCII training text with LF line endings and at
   least two distinct symbols among uppercased letters and whitespace within
   lines. A carriage return in the codebook would split a row in the Python
   readers.

   printCodes traverses a caller-supplied Node tree separately to collect codes.
*/

#include <cctype>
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

// Store each leaf's code in huffmanCodes, starting with prefix and
// appending 0 for a left edge or 1 for a right edge.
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

// Read an ASCII training stream to EOF and return a character-to-code map.
// Count letters in uppercase and include whitespace within lines. Supply at
// least one counted character so the tree has a root.
// One distinct counted character gets an empty code, so its repetitions
// produce an empty bit string and their count is lost during compression.
unordered_map<char, string> generateHuffmanCodes(istream &input) {
    unordered_map<char, unsigned> frequencies;
    string line;
    while (getline(input, line)) {
        for (char symbol : line) {
            if (isalpha(symbol) || isspace(symbol)) {
                frequencies[toupper(symbol)]++;
            }
        }
    }

    priority_queue<Node *, vector<Node *>, comp> treesByFrequency;
    for (const auto &entry : frequencies) {
        treesByFrequency.push(new Node(entry.first, entry.second));
    }
    while (treesByFrequency.size() > 1) {
        Node *left = treesByFrequency.top();
        treesByFrequency.pop();
        Node *right = treesByFrequency.top();
        treesByFrequency.pop();

        Node *mergedNode = new Node('$', left->freq + right->freq);
        mergedNode->left = left;
        mergedNode->right = right;

        treesByFrequency.push(mergedNode);
    }
    Node *root = treesByFrequency.top();
    unordered_map<char, string> huffmanCodes;
    queue<pair<Node *, string>> pendingPaths;
    pendingPaths.push({root, ""});
    while (!pendingPaths.empty()) {
        Node *current = pendingPaths.front().first;
        string currentCode = pendingPaths.front().second;
        pendingPaths.pop();
        if (current->left) {
            pendingPaths.push({current->left, currentCode + "0"});
        }
        if (current->right) {
            pendingPaths.push({current->right, currentCode + "1"});
        }
        if (!current->left && !current->right) {
            huffmanCodes[current->symbol] = currentCode;
        }
    }
    delete root;
    return huffmanCodes;
}

// Opening the codebook truncates it before training is read, so a shared
// path can erase the training text. Stream errors go unchecked. A failed
// training open leaves the tree queue empty. If codebook output fails,
// main can still print rows to standard output and return 0.
int main() {
    string trainingPath;
    cout << "Enter file name: ";
    getline(cin, trainingPath);
    ifstream input(trainingPath);
    string codebookPath;
    cout << "Enter your output file name, where your codes will be saved: ";
    getline(cin, codebookPath);
    ofstream outputFile(codebookPath);
    unordered_map<char, string> huffmanCodes = generateHuffmanCodes(input);
    for (const auto &entry : huffmanCodes) {
        cout << entry.first << " " << entry.second << "\n";
        outputFile << entry.first << " " << entry.second << "\n";
    }
    return 0;
}

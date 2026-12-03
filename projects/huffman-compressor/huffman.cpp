/*
 * Train a Huffman codebook on a text file. Run this program and enter the
 * training file and codebook output paths. The console shows the generated
 * rows. Pass the saved codebook to compressor.py and reuse it with
 * decompressor.py for the resulting bit stream. Row order can vary.
 *
 * For a round trip of the text the encoder keeps, use ASCII training text
 * with LF line endings. Include the letters and spaces you want to encode,
 * with at least two distinct symbols after uppercasing.
 *
 * Each row has one literal symbol, one space separator and its bit code.
 * For training text `AAAA  BBB`, the rows are as follows.
 *
 *     A 0
 *       10
 *     B 11
 *
 * The second row starts with two spaces, one for the symbol and one for the
 * separator. With this codebook, compressor.py writes `01011` for `A B`.
 *
 * Call generateHuffmanCodes for the symbol-to-code map without file output.
 * Call printCodes to collect codes from an existing tree.
 */
#include <iostream>
#include <fstream>
#include <unordered_map>
#include <string>
#include <queue>
using namespace std;
struct Node{
    char symbol;
    unsigned freq;
    Node *left;
    Node *right;

    Node(char symbol, unsigned freq) : symbol(symbol), freq(freq), left(nullptr), right(nullptr) {}
};

struct comp{
    bool operator()(Node *l, Node *r){
        return l->freq > r->freq;
    }
};

// Assign each leaf's code in huffmanCodes, starting with the supplied prefix.
// A null root leaves the map untouched. The function writes only to the map.
// generateHuffmanCodes uses its own tree traversal.
void printCodes(Node *root, string prefix, unordered_map<char, string> &huffmanCodes){
    if (!root){
        return;
    }
    printCodes(root->left, prefix + "0", huffmanCodes);
    printCodes(root->right, prefix + "1", huffmanCodes);
    if (!root->left && !root->right){
        huffmanCodes[root->symbol] = prefix;
    }
}
// Build a codebook from the remaining stream. Count letters in uppercase
// and whitespace as read after getline consumes LF delimiters. Supply ASCII
// input because the trainer classifies raw bytes. Use LF line endings for
// the Python workflow. A retained carriage return can become a codebook
// symbol that Python reads as a row break.
// Merge the two least frequent trees until one remains. Each leaf's code
// follows its path from the root, using 0 for left and 1 for right.
// Supply at least one accepted symbol. With just one distinct symbol, its
// code is the empty string and the encoded stream loses the repetition count.
// The tree's descendant nodes remain allocated after the call.
unordered_map<char, string> generateHuffmanCodes(istream &input) {
    unordered_map<char, unsigned> symbolFrequencies;
    string line;
    while (getline(input, line)) {
        for (char c : line) {
            if (isalpha(c) || isspace(c)) {
                symbolFrequencies[toupper(c)]++;
            }
        }
    }

    priority_queue<Node *, vector<Node *>, comp> treesByFrequency;
    for (const auto &entry : symbolFrequencies) {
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
// Supply a readable training file and a separate, writable codebook path.
// Opening the output truncates any existing file before training reads begin.
// Unreadable input or input without accepted symbols can cause undefined
// behavior after truncation by accessing the top of an empty queue.
// A failed codebook open or write can still leave echoed rows and exit status 0.
int main(){
    string trainingPath;
    cout<<"Enter file name: ";
    getline(cin, trainingPath);
    ifstream input (trainingPath);
    string codebookPath;
    cout<<"Enter your output file name, where your codes will be saved: ";
    getline(cin, codebookPath);
    ofstream outputFile(codebookPath);
    unordered_map<char, string> huffmanCodes = generateHuffmanCodes(input);
    for (const auto &pair : huffmanCodes) {
        cout << pair.first << " " << pair.second << "\n";
        outputFile << pair.first << " " << pair.second << "\n";
    }
    return 0;
}

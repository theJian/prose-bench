/*
 * Build a Huffman code table from sample text. `main` reads a filename,
 * calls `generateHuffmanCodes`, and writes the table for `compressor.py`
 * and `decompressor.py` to share. The compressor uses the table to turn
 * symbols into text bits. The decompressor uses it to turn those bits
 * back into symbols.
 *
 * Each row holds one symbol, a literal space separator, and the code as
 * `0` and `1` characters, followed by a newline. This row assigns `0` to
 * the space symbol, with `|` marking the row boundaries:
 *
 *     |  0|
 *
 * The first space is the symbol and the second is the separator. Both
 * Python scripts split at the last space to preserve the space symbol.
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

// Add the leaf codes under `root` to `huffmanCodes`, using `str` as the
// path to that subtree. A left edge appends `0` and a right edge appends `1`.
void printCodes(Node *root, string str, unordered_map<char, string> &huffmanCodes){
    if (!root){
        return;
    }
    printCodes(root->left, str + "0", huffmanCodes);
    printCodes(root->right, str + "1", huffmanCodes);
    if (!root->left && !root->right){
        huffmanCodes[root->symbol] = str;
    }
}
// Read `input` to exhaustion and return a code for each supported symbol.
// The frequency count uses uppercased letters and whitespace within lines.
// `input` must contain at least one such symbol.
//
// Each symbol is a leaf, and its code records the path from the root (`0`
// for left, `1` for right). Since no path to a leaf continues to another
// leaf, the decoder can emit a symbol as soon as its code matches. With a
// single distinct symbol, the root is the only leaf and its path is empty,
// so repetitions of that symbol contribute no bits for the decoder to read.
//
// Merge the two least frequent subtrees at each step. Each merge adds a
// bit to every leaf code in those subtrees, so the queue uses their total
// frequencies to choose where to add the extra bits. Once one tree remains,
// walk it to collect the leaf codes.
unordered_map<char, string> generateHuffmanCodes(istream &input) {
    unordered_map<char, unsigned> freq;
    string line;
    while (getline(input, line)) {
        for (char c : line) {
            if (isalpha(c) || isspace(c)) {
                freq[toupper(c)]++;
            }
        }
    }

    priority_queue<Node *, vector<Node *>, comp> pq;
    for (const auto &pair : freq) {
        pq.push(new Node(pair.first, pair.second));
    }
    while (pq.size() > 1) {
        Node *left = pq.top();
        pq.pop();
        Node *right = pq.top();
        pq.pop();

        Node *mergedNode = new Node('$', left->freq + right->freq);
        mergedNode->left = left;
        mergedNode->right = right;

        pq.push(mergedNode);
    }
    Node *root = pq.top();
    unordered_map<char, string> huffmanCodes;
    queue<pair<Node *, string>> q;
    q.push({root, ""});
    while (!q.empty()) {
        Node *current = q.front().first;
        string currentCode = q.front().second;
        q.pop();
        if (current->left) {
            q.push({current->left, currentCode + "0"});
        }
        if (current->right) {
            q.push({current->right, currentCode + "1"});
        }
        if (!current->left && !current->right) {
            huffmanCodes[current->symbol] = currentCode;
        }
    }
    delete root;
    return huffmanCodes;
}
int main(){
    string file;
    cout<<"Enter file name: ";
    getline(cin, file);
    ifstream input (file);
    string ofile;
    cout<<"Enter your output file name, where your codes will be saved: ";
    getline(cin, ofile);
    ofstream outputFile(ofile);
    unordered_map<char, string> huffmanCodes = generateHuffmanCodes(input);
    for (const auto &pair : huffmanCodes) {
        cout << pair.first << " " << pair.second << "\n";
        outputFile << pair.first << " " << pair.second << "\n";
    }
    return 0;
}

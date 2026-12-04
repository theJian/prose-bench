/// Builds the Huffman code table used by `compressor.py` and `decompressor.py`.
/// Run `main` with a source text file and a destination for the table. Pass
/// that same table to both Python scripts so they agree on each symbol's code.
///
/// Each row contains one symbol, one separating space, and a string of bits.
/// This example row assigns `0` to the space character. The bars mark the row
/// boundaries. The first space is the symbol and the second is the separator.
///
///     |  0|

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

/// Add the leaf codes below `root` to `huffmanCodes`, starting with `str` as
/// the code prefix at `root`.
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
/// Read `input` to exhaustion, count letters in uppercase and whitespace
/// within each line, and return a code for each counted symbol. The input
/// must contain at least one symbol to count.
///
/// Each symbol sits at a leaf. Its code is the path from the root, with `0`
/// for a left branch and `1` for a right branch. A lone symbol occupies the
/// root and has an empty code. The encoder writes zero bits per occurrence,
/// which loses the occurrence count.
///
/// Start with a leaf for each counted symbol. Repeatedly make the two trees
/// with the lowest total counts siblings under a new parent. Each merge adds
/// one bit to the paths of both trees, so merging the least frequent groups
/// first minimizes the total number of bits weighted by the symbol counts.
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

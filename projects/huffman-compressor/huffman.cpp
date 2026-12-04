// main reads a source file and writes the codebook used by the Python
// compressor and decompressor. Each row contains a symbol, one space, and
// its code. A row like "  010" assigns 010 to the space character.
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
// Read input line by line, counting letters and whitespace in uppercase.
// getline consumes the newline delimiters, so they never enter the codebook.
// Return a symbol-to-code map. The input must contain a countable symbol.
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
    // Each code is the path from the root to a leaf, with 0 for a left edge
    // and 1 for a right edge. A merge adds one edge to every path in the two
    // subtrees. Merge the two lowest total frequencies first so those extra
    // bits initially apply to the fewest symbol occurrences.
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
    // A tree with one symbol has a leaf at the root and assigns it an empty code.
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

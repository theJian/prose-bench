/**
 * Build the Huffman codebook used by `compressor.py` and `decompressor.py`.
 * `main` prompts for the source and codebook paths and writes the mapping
 * from `generateHuffmanCodes` to the codebook and standard output.
 *
 * Each codebook line contains one symbol, a space separator, and the code
 * as text. Here are two example rows, with `|` marking their boundaries.
 *
 *     |A 10|
 *     |  01|
 *
 * In the second row, the first space is the symbol and the second is the
 * separator. Both Python scripts split each row at its last space.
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

/**
 * Record the leaf codes below `root` in `huffmanCodes`, starting with `str`
 * as the path to `root`. A null `root` leaves the map unchanged.
 */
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
/**
 * Consume `input` and return a map from each retained symbol to its bit
 * string. Count letters as uppercase, include whitespace within each line,
 * and omit line delimiters and other characters. The stream must contain at
 * least one retained symbol.
 *
 * Each symbol is a leaf. Its code is the path from the root, with `0` for
 * left branches and `1` for right branches. A single leaf at the root has
 * an empty code.
 *
 * Build the tree by repeatedly merging the two least frequent subtrees.
 * Their parent goes back into the queue with their combined frequency, so
 * low-frequency branches can merge again and end up deeper in the tree.
 */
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

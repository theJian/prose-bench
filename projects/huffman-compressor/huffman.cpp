/**
 * Build a Huffman codebook from a text file. generateHuffmanCodes folds letter
 * case, counts symbols, and builds a tree by repeatedly merging the two least
 * frequent nodes. main prompts for the training and output paths, then
 * prints and saves the codebook used by compressor.py and decompressor.py.
 *
 * Use LF line endings in training files to keep carriage returns out of the
 * codebook. Each row holds one symbol, a space separator, and its code.
 * The second row below begins with two spaces, for the symbol and separator.
 *
 * ```text
 * A 0
 *   1
 * ```
 */
#include <iostream>
#include <fstream>
#include <unordered_map>
#include <string>
#include <queue>
using namespace std;

// Leaves hold input symbols. A branch carries the combined count of its children.
struct Node{
    char symbol;
    unsigned freq;
    Node *left;
    Node *right;

    Node(char symbol, unsigned freq) : symbol(symbol), freq(freq), left(nullptr), right(nullptr) {}
};

// Order the priority queue so the least frequent node comes first.
struct comp{
    bool operator()(Node *l, Node *r){
        return l->freq > r->freq;
    }
};

// Recursively fill huffmanCodes with leaf codes below root, starting with
// prefix str. The CLI uses the queue traversal in generateHuffmanCodes.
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

// Return codes for letters and whitespace in ASCII input, folding letters to
// uppercase. Newline delimiters are skipped. The input must contain at least
// one eligible character within a line. A lone symbol has an empty code.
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
    // Each path from root to leaf forms a code, with 0 for left and 1 for right.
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

// Prompt for a readable training file and a writable destination. Write the
// codebook to both the terminal and the destination.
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

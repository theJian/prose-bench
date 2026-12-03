// Builds the codebook that compressor.py and decompressor.py share. main
// prompts for a sample text file and a codebook destination. Each codebook row
// contains one character, a literal space, and its code as text digits.
//
// Example rows, with | marking the row boundaries:
//     |A 0|
//     |  10|
//     |B 11|
// In the second row, the first space is the character and the second is the
// separator. Both Python scripts split at the last literal space in the row.

#include <iostream>
#include <fstream>
#include <unordered_map>
#include <string>
#include <queue>
using namespace std;

/// A Huffman tree node. Leaves represent characters and internal nodes carry
/// the combined frequency of their children.
struct Node{
    char symbol;
    unsigned freq;
    Node *left;
    Node *right;

    Node(char symbol, unsigned freq) : symbol(symbol), freq(freq), left(nullptr), right(nullptr) {}
};

/// Orders the priority queue so the lowest-frequency node comes first.
struct comp{
    bool operator()(Node *l, Node *r){
        return l->freq > r->freq;
    }
};

/// Recursively adds leaf codes to huffmanCodes, starting with str as the
/// prefix for root. A null root leaves the map unchanged. Each leaf replaces
/// any existing code for its character. generateHuffmanCodes performs its own
/// breadth-first walk.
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

/// Reads lines from input through EOF, omitting their newline delimiters.
/// Counts uppercase forms of letters and also counts whitespace. Repeatedly
/// merges the two least frequent nodes, then returns each leaf's path as a
/// code, with 0 for a left edge and 1 for a right edge.
/// input must contain at least one counted character. With a single distinct
/// character, its code is empty because it is the root and has no path edges.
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

/// Prompts for file paths and opens the destination for overwrite before
/// reading the sample. Use a different file for the destination. Writes the
/// resulting codebook rows to standard output and the destination file.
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

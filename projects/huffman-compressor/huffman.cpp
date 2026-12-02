/** @file
 * Build the Huffman codebook used by compressor.py and decompressor.py.
 * Run this program first and enter a training text path and a writable
 * codebook output path. Use separate files since the program opens the
 * output before it reads the training text. Supply a readable training file
 * with at least two distinct symbols after filtering and uppercasing. With
 * just one symbol the code is empty, so the decoder cannot recover its count.
 * Use ASCII training text with LF line endings. A carriage return retained in
 * the codebook can split a row when Python reads it. Both Python programs
 * use the resulting codebook.
 *
 * This training file has two symbols, A and space.
 *
 *     AA A
 *
 * generateHuffmanCodes(input) counts letters and whitespace as uppercase
 * symbols. Reading the training text line by line consumes the LF separators
 * before counting, so they stay out of the codebook. The generator combines
 * the two least frequent nodes until one tree remains. Left edges add 0 to a
 * code and right edges add 1.
 *
 * main writes each row to the codebook and standard output. Each row has
 * one symbol, a separating space, and its code. The training file above
 * produces these rows in unspecified order (␠ marks a literal space).
 *
 *     A␠1
 *     ␠␠0
 *
 * The program can print these rows even if writing the file fails.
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

// Unused recursive traversal that adds leaf codes using str as their prefix.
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
// Return a code table for letters and whitespace from the input lines.
// getline consumes LF separators. A carriage return can remain in the line.
// Supply at least two distinct symbols after uppercasing. With none, the
// root lookup calls top() on an empty queue. A single symbol gets an empty
// code.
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

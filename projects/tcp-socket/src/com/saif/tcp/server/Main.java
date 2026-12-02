package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * Start the TCP echo listener and dispatch connections to {@link ServerThread}.
 * {@link #main(String[])} listens on port 5000 and starts one worker per
 * connection via {@link ServerThread#start()}. Workers own the sockets and
 * implement the line protocol. The accept loop reports listener I/O errors
 * to standard output and then exits.
 */
public class Main {

    /**
     * Run the accept loop until the listener encounters an I/O error.
     *
     * @param args unused command-line arguments
     */
    public static void main(String[] args) {
        try (ServerSocket serverSocket = new ServerSocket(5000)) {
            while (true) {
                new ServerThread(serverSocket.accept()).start();
            }

        } catch (IOException e) {
            System.out.println("Server Error: " + e.getMessage());
        }
    }
}

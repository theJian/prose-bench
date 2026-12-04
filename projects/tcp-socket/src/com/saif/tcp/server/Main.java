package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * Starts the TCP echo server and hands each accepted connection to its own
 * {@link ServerThread}. The server can accept another client while a worker
 * waits for input from its client.
 */
public class Main {

    /**
     * Listens on port 5000 until opening the listener or accepting a connection
     * fails with an I/O error.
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

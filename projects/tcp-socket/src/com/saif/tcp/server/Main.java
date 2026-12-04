package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * Entry point for the line-based TCP echo server. {@link #main(String[])} owns
 * the listening socket and gives each accepted connection to its own
 * {@link ServerThread}.
 */
public class Main {

    /**
     * Listens on TCP port 5000 and starts a worker for each accepted connection.
     * If opening the listener or accepting a connection fails with an I/O
     * exception, prints the error to standard output and stops accepting clients.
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

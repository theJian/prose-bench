package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * Run {@link #main(String[])} to listen for TCP echo clients on port 5000. The listener starts a
 * {@link ServerThread} for each accepted connection and waits for more connections
 * while each worker handles its client.
 */
public class Main {

    /**
     * Runs the listener. A bind or accept failure ends the listener and prints an error
     * to standard output.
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

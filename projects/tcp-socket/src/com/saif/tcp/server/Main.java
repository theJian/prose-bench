package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * Entry point for the TCP echo server. Clients exchange one line at a time.
 * Each input line receives an echo unless it equals {@code exit}, ignoring
 * letter case, which ends the session.
 */
public class Main {

    /**
     * Listens on port 5000 and hands each accepted socket to a new
     * {@link ServerThread}. Each worker owns its client socket, leaving the
     * listener free to accept the next connection.
     *
     * @param args command-line arguments, ignored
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

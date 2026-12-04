package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * Entry point for the TCP echo server. The listener hands each accepted socket
 * to a {@link ServerThread}, which handles that client while the listener
 * accepts more connections.
 */
public class Main {

    /** Listens on port {@code 5000} until an I/O error stops the listener. */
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

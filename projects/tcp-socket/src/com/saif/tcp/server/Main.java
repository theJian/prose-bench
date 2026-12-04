package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/** Entry point for the TCP echo server. */
public class Main {

    /**
     * Listens on port 5000 and hands each accepted connection to its own
     * {@link ServerThread}, which handles the client while this loop accepts others.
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

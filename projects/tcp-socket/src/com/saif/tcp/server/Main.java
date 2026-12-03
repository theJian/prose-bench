package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * Entry point for the line echo server. {@link #main(String[])} listens on TCP
 * port 5000 and starts one {@link ServerThread} for each accepted client socket.
 * The worker takes ownership of the socket and handles the exchange in
 * {@link ServerThread#run()}.
 */
public class Main {

    /**
     * Binds the listener and accepts clients until an I/O error stops the loop.
     * Reports listener bind or accept errors to the console.
     *
     * @param args command-line arguments, which are ignored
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

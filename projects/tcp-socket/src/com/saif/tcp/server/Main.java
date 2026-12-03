package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * TCP listener for the echo server. {@link #main(String[])} binds port 5000 on all
 * local interfaces. It hands each accepted socket to a new {@link ServerThread}
 * and starts the worker. The listener keeps accepting connections while workers
 * handle their sessions.
 */
public class Main {

    /**
     * Runs the listener until a bind or accept I/O error occurs, then prints the
     * error and returns.
     *
     * @param args ignored command-line arguments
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

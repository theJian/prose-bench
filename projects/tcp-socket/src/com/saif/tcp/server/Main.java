package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * TCP listener for the echo server. It hands each accepted socket to a worker
 * so it can keep accepting connections while workers exchange lines with clients.
 */
public class Main {

    /** Listen for connections on port 5000 until a listener I/O error occurs. */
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

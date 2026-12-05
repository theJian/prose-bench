package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/** Listener for the line-based TCP echo service. */
public class Main {

    /**
     * Listens on TCP port 5000. Each accepted socket goes to a new
     * {@link ServerThread}, so the listener can accept another client while
     * the previous one waits for input.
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

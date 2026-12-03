package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;
import java.net.Socket;

/**
 * Listens for TCP connections on port 5000. {@link #main(String[])} starts a
 * {@link ServerThread} for each connection so it can accept the next client
 * while existing clients exchange lines with their workers.
 */
public class Main {

    /**
     * Opens the listening socket and hands each accepted socket to a worker.
     * An I/O failure while opening or accepting ends the listener and prints
     * the error. Each worker owns and closes its accepted socket.
     *
     * @param args unused command-line arguments
     */
    public static void main(String[] args) {
        try (ServerSocket serverSocket = new ServerSocket(5000)) {
            while (true) {
                Socket clientSocket = serverSocket.accept();
                new ServerThread(clientSocket).start();
            }

        } catch (IOException e) {
            System.out.println("Server Error: " + e.getMessage());
        }
    }
}

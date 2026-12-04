package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * Accepts connections for the TCP echo server. A separate {@link ServerThread}
 * owns each accepted socket, so one client can wait for input while the server
 * accepts another connection.
 */
public class Main {

    /**
     * Listens on port 5000 and starts a worker for each client. A failure to
     * open the listener or accept a connection ends the accept loop.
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
